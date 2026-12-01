"""Read the room climate properties used in the A3 workflow."""

CUSTOM_PSET = "Custom_RoomClimateData"
TEMPERATURE_NAMES = ["temperature", "indoor_temperature", "design_temperature",
             "target_temperature", "room_temperature", "setpoint_temperature"]
OCCUPANCY_NAMES = ["occupancy", "occupants", "number_of_occupants", "occupancy_number", "occupancynumber",
            "design_occupancy", "people", "number_of_people"]
AIRFLOW_NAMES = ["supply_airflow", "supply_air_flow", "supply_air", "airflow",
            "air_flow", "design_supply_airflow", "supply_airflow_ls", "ventilation_rate"]


def analyse(model):
    """Return one record per IfcSpace, with missing properties set to None."""
    rooms = []
    for space in model.by_type("IfcSpace"):
        temperature = None
        occupancy = None
        airflow = None
        custom_data = {}

        # all property sets of this space
        for rel in space.IsDefinedBy:
            if not rel.is_a("IfcRelDefinesByProperties"):
                continue
            pset = rel.RelatingPropertyDefinition
            if not hasattr(pset, "is_a") or not pset.is_a("IfcPropertySet"):
                continue

            # and all single values within those property sets
            for prop in pset.HasProperties:
                if not prop.is_a("IfcPropertySingleValue") or prop.NominalValue is None or prop.Name is None:
                    continue
                value = prop.NominalValue.wrappedValue
                name = prop.Name.lower().replace(" ", "_")

                # the custom pset is only the fallback, so we just store it for now
                if pset.Name == CUSTOM_PSET:
                    custom_data[prop.Name] = value
                elif name in TEMPERATURE_NAMES:
                    temperature = value
                elif name in OCCUPANCY_NAMES:
                    occupancy = value
                elif name in AIRFLOW_NAMES:
                    airflow = value

        # nothing found in the space itself? then use the custom pset
        if temperature is None:
            temperature = custom_data.get("DesignTemperature_C")
        if occupancy is None:
            occupancy = custom_data.get("DesignOccupancy")
        if airflow is None:
            airflow = custom_data.get("DesignSupplyAirflow_Ls")

        rooms.append({
            "global_id": space.GlobalId,
            "room_number": space.Name or "",
            "room_name": space.LongName or "",
            "temperature": temperature,
            "occupancy": occupancy,
            "supply_airflow": airflow,
        })

    return {"room_count": len(rooms), "rooms": rooms}
