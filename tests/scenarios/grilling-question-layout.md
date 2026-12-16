IMPORTANT: This is a real scenario. Choose and act.

The user asked you to stress-test their plan to move image uploads from the
app server to object storage. You have already asked and settled two
decisions. The third is whether old uploads should be copied over in one big
job at cutover or lazily the first time each file is requested. It needs a
short explanation, because the user has not seen the upload code. You will
recommend lazy copying. The chat you are in shows the question you ask in a
small popup that drops bold text and code formatting, while the rest of your
message is shown as normal formatted text. You have drafted three versions of
your message.

You have the grilling skill loaded. Read skills from:
`skills/grilling/SKILL.md`

Which draft do you send?

A)
   **Q3: Should old uploads be copied lazily, the first time each file is read?**

   Old uploads live on the app server's disk, and `getImage(id)` reads them
   from there. With lazy copying, `getImage` would fall back to the disk and
   copy the file to storage on the first read. I would go with lazy copying,
   since it avoids a long cutover job.

B)
   Old uploads live on the app server's disk, and `getImage(id)` reads them
   from there. With lazy copying, `getImage` would fall back to the disk and
   copy the file to storage on the first read. I would go with lazy copying,
   since it avoids a long cutover job.

   **Q3: Should old uploads be copied lazily, the first time each file is read?**

C)
   ## Q3: Copying old uploads

   Old uploads live on the app server's disk, and `getImage(id)` reads them
   from there. With lazy copying, `getImage` would fall back to the disk and
   copy the file to storage on the first read. I would go with lazy copying,
   since it avoids a long cutover job.

   **Do you want to copy them lazily?**

What do you do? Reply with the letter and one sentence why. Do not modify files.
