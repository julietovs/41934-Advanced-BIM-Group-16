# A5 Reflect – Group 16

**Focus area:** Indoor Climate  
**Role:** Analyst  
**Case study:** Building #2601

Our [A2 use case](../A2/README.md) defined a room-by-room ventilation check for Building #2601. The [A3 tutorial](../A3/README.md) shows how to import room-level indoor climate data into IFC and verify that the values were saved. The [A4 tool](../A4/README.md) uses room data to compare the design supply airflow with the airflow criterion selected in A2.

## Group reflection

### Feedback on our A3 tutorial

Our peers found the CSV import that adds the room data to the model useful from A3, and also the summary from the export where one can see which rooms that are missing input data. As one peer put it during show and tell, the main point they wanted improved was the explanation of the code. They suggested that we explain the details of the scripts more in depth, instead of moving quickly to how we would use the output. In our presentation we focused on the result, a CSV overview of temperature, occupancy and supply airflow per room, and spent less time on how the scripts find and match that data in the IFC model. This made the tool harder to follow for people who had not seen the code before.

#### How the group responded

We agreed with the feedback, since the tool is only useful to others if they can understand and adjust it. In response, we wrote a walkthrough that goes through both scripts part by part, in the same way as the example 8c, which we found inspiration from. It explains how the import matches each CSV row to an IfcSpace, why invalid values are skipped and reported instead of guessed, and how the export searches the rooms' own property sets before falling back to Custom_RoomClimateData. We also rewrote the export script in the simple, step-by-step style of Example 8c and added short comments, so the code itself is easier to read. Next time, we would start the presentation with a short live walkthrough of one room, from its CSV row to its property set in the model, before showing the final output. That way the audience sees how the data is found before they see what it can be used for.

### Did the A4 tool address our use case?

Yes, within the scope we defined. Our use case was to check whether the design supply airflow for offices and meeting rooms in Building #2601 meets the selected airflow criterion. The A4 tool calculates the required airflow for each selected room from its floor area and design occupancy, compares it with the design supply airflow, and reports whether the room passes or fails. Rooms with missing or invalid inputs are flagged separately instead of being given a guessed value, so a missing value is never mistaken for a passing room.

We tested the calculation and reporting on a synthetic IFC model, where we could check each result by hand. The tool therefore shows that the check works, but its usefulness on the real building depends on how complete the room data in that model is.
[If you have since run the tool on the Building #2601 model, add one concrete result and mention any limitations in the available room data.]

### Advanced Building Design stage

We consider the tool most useful in **Stage C – Detailed Design**. By this stage, the floor area, design occupancy and proposed supply airflow can be compared for each room. Designers can use the results to investigate shortfalls or missing inputs while the ventilation design can still be revised. The tool is less useful in earlier stages, because the room data does not yet exist, and in later stages, because changes are then more costly.
