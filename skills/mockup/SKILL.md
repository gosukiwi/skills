---
name: mockup
description: Show visual options in a quick throwaway HTML page, outside the app's code. Use when the user asks for a mockup, or when a decision depends on how something looks or where it goes.
---

A mockup lets the user see a visual decision before anyone builds it. It is one static HTML file in a temp directory. The app's code is never touched: no variants on a real page, no scratch route.

- **Options:** side by side on one page, labelled, with your recommendation marked. If the user asked to see one specific idea, show just that.
- **Look:** use the app's real colors and fonts if it has them, and realistic content. Copy enough of the surrounding page to judge the options in place.
- **Scope:** only the part being decided. Keep it cheap: no build step, no polish, and no working controls unless the decision is about an interaction.

Open the file in the browser. If it can't be opened, give its full path. Then ask in chat which option the user wants, with your recommendation and the reason for it.

When the user chooses, state the choice in one line and stop. Building it is a separate request; if another skill sent you here, go back to it.
