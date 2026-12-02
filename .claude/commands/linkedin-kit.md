---
description: Build a LinkedIn kit for one job (profile links, connection notes with a short resume link, after-accept message). You send them by hand.
argument-hint: <job folder under output/, e.g. dassault-billing-analyst>
---

Run the `linkedin-kit` agent for `output/$ARGUMENTS/`. It needs `people.json` in that folder and the user's resume link (Google Drive, anyone with the link can view). It never opens or operates LinkedIn: the user sends every request by hand.
