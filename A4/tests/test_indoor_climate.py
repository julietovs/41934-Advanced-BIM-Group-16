import json
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

import ifcopenshell
from ifcopenshell.api import pset, root

ROOT = Path(__file__).resolve().parents[1]


def example_model():
    model = ifcopenshell.file(schema="IFC4")
    room = root.create_entity(model, ifc_class="IfcSpace", name="113")
    room.LongName = "Example room"
    custom = pset.add_pset(model, product=room, name="Custom_RoomClimateData")
    pset.edit_pset(model, pset=custom, properties={
        "DesignTemperature_C": 22.0,
        "DesignOccupancy": 3,
        "DesignSupplyAirflow_Ls": 30.0,
    })
    existing = pset.add_pset(model, product=room, name="Pset_SpaceOccupancyRequirements")
    pset.edit_pset(model, pset=existing, properties={"OccupancyNumber": 0})
    root.create_entity(model, ifc_class="IfcSpace", name="114")
    return model


class IndoorClimateTest(unittest.TestCase):
    def test_runner_reads_existing_fallback_and_missing_values(self):
        with tempfile.TemporaryDirectory() as directory:
            workspace = Path(directory)
            model_path = workspace / "example.ifc"
            example_model().write(str(model_path))
            output_root = workspace / "results"
            subprocess.run(
                [sys.executable, str(ROOT / "runall.py"), str(model_path),
                 "--results-dir", str(output_root)],
                check=True,
                capture_output=True,
                text=True,
            )
            (output,) = output_root.glob("indoor_climate/run-*/result.json")
            result = json.loads(output.read_text(encoding="utf-8"))

        self.assertEqual(result["room_count"], 2)
        rooms = {room["room_number"]: room for room in result["rooms"]}
        self.assertEqual(rooms["113"]["temperature"], 22.0)
        self.assertEqual(rooms["113"]["occupancy"], 0)
        self.assertEqual(rooms["113"]["supply_airflow"], 30.0)
        for field in ("temperature", "occupancy", "supply_airflow"):
            self.assertIsNone(rooms["114"][field])
