# Modeling

Directory entry: F-Modeling

The order below is the one the user set. Do not rewrite it.

After the user asks for a model, follow this order. Do not skip a step.

1. Find shape and material references on the web, show them to the user, and ask. This step does not build a white mesh and does not send anything to Meshy.
2. Build the white mesh from the user's answer.
3. Write the prompt.
4. Only then build the model.

Find references, write the prompt, and build the model only after it matches my requirements completely.

After the references and the prompt are written, list every requirement the user stated this time, and check each one against the prompt. If one is missing, change the prompt and do not build yet. Build only after every one is written in.

Every modeling job tells the user which information they should still provide. The user has already said this. From now on, treat it as already said. Do not wait for them to say it again. Ask about facts that are not settled yet and that would change the result: where it is used, the style, the size, the pose, which shape to keep from the reference, which material to use, what must not appear, and whether it is a game prop or needs a rig. Before the user answers, do not build a white mesh, do not write the final prompt, and do not send it to Meshy.

I have Blender. From now on you can render with it and then edit the model yourself.

Blender is at `E:\blender\blender.exe`. From now on, render a model and edit a model with this Blender. Do not ask again.

From now on, every picture you show must be something I can see directly here.

When showing the user a picture, the picture appears in that same conversation turn. Do not write only a file path.

Write it as `![caption](_参考预览/file.png)`. The path starts at the project root and uses only forward slashes. An absolute path with backslashes, such as `E:\...`, does not become a picture in the conversation. That is the same as writing only a path. That writing cannot be used again.

Do not stop before the task is finished.

This turn does not end until the acceptance criteria are met. A document, a reference, a half-finished script, and the word "continue" are not completion. This time is finished only when the model is in the project and the picture the user should see has appeared in that same conversation turn.

"Ask" and "stop and ask", in the thought chain and in step 1 above, are used only when a fact is missing that would change the result and that the user has not already written. If the same sentence already says where it is used, which shape to keep, which material, what to leave out, and whether it needs a rig, those words are the answer. Finish the four steps. Do not stop once more to wait for the next message.

"Walk through the process again" does not mean stopping at step 1. When the same message already gives the answer in its acceptance criteria, build the white mesh, check it against the prompt, build the model, bind the rig, and put it in the project. Do not end in the middle.
