## Individual reflection – Julie Søfting Tovslid

**Group 16 · Indoor Climate · Analyst**


### Am I likely to use OpenBIM tools in my thesis?

My first choice for a thesis would probably be a question about ventilation or indoor climate. I am more curious about how a building performs and what design decisions affect that performance. I could see myself using OpenBIM if it helps me answer that kind of question. For example, if I were comparing ventilation strategies in a simulation, I could use an IFC model to get room areas and check them against the occupancy assumptions in a room schedule.

Whether I would use OpenBIM would depend on the models I had access to and how much of the information I could reuse. For a small case study, I might only need to enter a few values by hand. If I were comparing several design options or working with many rooms, it could be worth setting up a repeatable way to extract and check the data. The course has made me more comfortable deciding where that extra work would pay off.

### Am I likely to use OpenBIM tools in my professional life over the next 10 years?

I can see myself using OpenBIM occasionally, especially if I work with ventilation or indoor climate in a team that already shares models across disciplines. If I received an updated architectural model after starting the ventilation design, I could use it to identify rooms where the area or intended use had changed. A room changing from an office to a meeting room could affect the design occupancy and airflow even if its geometry stayed the same.

I would probably use tools and workflows that are already in place. The experience with Python would still help me understand what a tool is reading from the model and what I need to check before using its output. I also think the coordination part will be useful in practice. I now have a better idea of what to ask an architect or another engineer for, and why it matters that we agree on which room and model version we are talking about.

## Wrap-up – A1 to A5

At the start of the course, I mostly thought of BIM as a way to build and share a 3D model. In A1, we tried to verify a thermal comfort claim and found that the temperature information we needed was missing from the IFC model. That was when I started to see the model as a source of information for other people’s work. A room could be clearly visible in the model, while the data needed to assess it still had to come from somewhere else.

In A2, that became a coordination question for me. A room-by-room ventilation check needed floor area, design occupancy and supply airflow for the same room, and those values could come from different sources. The exercises in class started to make more sense when I could connect them to that problem. Working with IFC properties helped me understand where to look for the data, and mapping the process in BPMN helped me see where information passed between tools and where it needed to be checked.

I probably learned the most from making the tutorial in A3. I could follow the steps myself, but explaining them to someone else made me realise how much I had taken for granted. For example, I had to explain how the script knows which `IfcSpace` a CSV row belongs to and how someone can check that the value ended up in the right place. Teaching the workflow made me go back through the code and understand what each part was doing. By A4, when we made the workflow reusable, I was more comfortable reading the scripts, following the data through them and knowing where to start looking when the output was different from what I expected.

Looking back in A5, I can see that my understanding of BIM has become more practical. Before starting a calculation, I now think more about who supplied the data, how it was linked to the room and how I can verify it. I also learned how much I get out of teaching something I have just learned myself. Having to explain why each step is there helped me understand the code and the workflow much better than I did when I first ran the scripts.
