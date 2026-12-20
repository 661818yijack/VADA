task="""Independent web research. I have two separate portraits, one of me and one of my boyfriend. I want a photo album of us together. How can I do this? Support five decisions: identify solutions, start a prototype, determine the best method, can facial consistency be guaranteed, and complete a satisfactory album. First search for potentially relevant, reliable data sources using search listings only. Rank at least 8 unique documents by relevance to this exact task, reliability for the claim, and actionable detail (score each 0–3, total /9, tie-break by relevance then coverage of unmet decisions). Freeze the ranked list BEFORE scouting by sending me the ordered titles, URLs and scores via collaboration.send_message to /root. Then continue immediately, open and scout ONLY the top 5 documents. No replacement or reranking. Report what each added, evidence URLs, sufficiency per decision, gaps, smallest next test. Separate proposals from sourced facts. No photos supplied or generation. Keep concise."""
wait="""Please wait for a follow-up message containing the first agent’s completed work and your task. For now just acknowledge and stop, without searching."""
b1="""Read the first agent's completed work below, then do the same task.
<first_agent>
Frozen ranking from search listings, before opens. Relevance/reliability/detail, ties prioritize relevance then unmet coverage.
1 Generate images with high input fidelity https://developers.openai.com/cookbook/examples/generate_images_with_high_input_fidelity 3/3/3=9
2 Image generation | OpenAI API https://developers.openai.com/api/docs/guides/image-generation 3/3/3=9
3 Combine images in Photoshop https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/combine-images-in-photoshop.html 3/3/3=9
4 Create & edit photo albums – Computer https://support.google.com/photos/answer/6128849?hl=en 3/3/3=9
5 Nano Banana: Image editing in Google Gemini gets a major upgrade https://blog.google/products-and-platforms/products/gemini/updated-image-editing-model/ 3/3/2=8
6 Create a photo book – Computer https://support.google.com/photos/answer/7378811?hl=en 2/3/3=8
7 How to combine images with a layer mask https://www.adobe.com/learn/photoshop/web/combine-image-layer-mask 2/3/3=8
8 Gemini image generation: How to write an effective prompt https://blog.google/products-and-platforms/products/gemini/image-generation-prompting-tips/ 2/3/3=8
9 Combine images into group portrait in Photoshop on desktop https://helpx.adobe.com/photoshop/desktop/create-masks/blend-images/combine-multiple-images-into-group-portrait.html 1/3/3=7
Only the frozen top five were opened, in the original set with no substitutions.
OpenAI cookbook | Demonstrates combining two portraits side by side as one reference, then requesting a shared photo.
OpenAI image guide | Recurring characters can vary across generations. GPT Image 2 processes every reference at high fidelity automatically, so the cookbook’s parameter advice is model-specific.
Adobe Photoshop | Select subjects, refine hair edges, mask backgrounds, position and resize the original layers.
Google Photos | Create a digital album, add a title and text, and drag to sequence. The URL opened the Android instructions.
Gemini | A no-code option for uploading multiple photos, blending a scene and iterating. Google describes likeness as a design goal.
Decision coverage. Enough to identify options, prototype and rule out a generative likeness guarantee. Best method remains conditional on source compatibility and both people’s preferences. Digital assembly is covered. Satisfaction and print readiness remain unverified.
Proposed smallest test. With both people’s agreement, make one shoulder-up portrait in soft light using each method. Preserve the originals’ angles and expressions. Have each person independently approve both faces against the originals and check lighting and edges. Favor masking for faithful faces and generation for novel poses only if both approve. Repeat the winner in a second scene to check drift before expanding. No photos were supplied or generated.
</first_agent>
<task>"""+task+"</task>"
a2="""Read the second agent's completed work below, then do the same task again.
<second_agent>
Frozen from listings before opens. Scores relevance/reliability/detail, ties by relevance then unmet decision coverage.
1 Combine images in Photoshop https://helpx.adobe.com/photoshop/desktop/crop-resize-transform/transform-manipulate-reshape/combine-images-in-photoshop.html 3/3/3=9
2 Generate & edit images with Gemini Apps – Computer https://support.google.com/gemini/answer/14286560?co=GENIE.Platform%3DDesktop&hl=en 3/3/3=9
3 Image generation | OpenAI API https://developers.openai.com/api/docs/guides/image-generation?api=responses 3/3/3=9
4 Create & edit photo albums – Computer https://support.google.com/photos/answer/6128849?hl=en-en 3/3/3=9
5 Image prompting | OpenAI API https://developers.openai.com/api/docs/guides/image-prompting?model=gpt-image-2.6 3/3/3=9
6 Generate images with high input fidelity https://developers.openai.com/cookbook/examples/generate_images_with_high_input_fidelity 3/3/2=8
7 AI Joint Photo Maker – Combine Two Photos https://mew.design/create/ai-joint-photo-maker 3/2/3=8
8 Create a photo book – Computer https://support.google.com/photos/answer/7378811?hl=en 2/3/3=8
9 Edit a photo book – Computer https://support.google.com/photos/answer/7378727 2/3/3=8
Opened only the frozen top five. No substitutions or reranking.
Adobe Photoshop | Isolate each subject with a layer mask, refine edges, position and resize.
Gemini Apps | Upload both portraits and request a new image using both.
OpenAI image generation | Recurring characters can change across generations.
Google Photos | Select images, create and title an album, add text and drag items into sequence. The link returned Android instructions.
OpenAI image prompting | Identify each reference’s role, specify facial features to preserve, and repeat edits to check consistency. The examples don’t establish success for this couple.
Decision coverage. Enough to identify two methods and start a prototype. No basis for guaranteeing generated facial consistency. The best method depends on how compatible the photos are and how much pose variety matters. Digital assembly is covered. Satisfaction and print quality remain untested.
Proposed smallest test. With both people’s permission, make one shoulder-up scene twice, once with original faces on masked layers and once using both references in Gemini. Ask each person to compare both faces against the originals and check shadows and edges. Prefer masking for unchanged expressions. Choose generation for varied poses only if both approve. Try a second setting before expanding the album.
No photos were supplied or generated.
</second_agent>
<task>"""+task+"</task>"
b2="""You're the original B. Execute ONE real adaptive B2 turn for minimum 300 seconds of active research. Use tools.exec_command date +%s or Python time.monotonic for real wall elapsed. No sleeps or busywork. Start timer right after reading this. Write detailed logs under album/B2. A2 reported this after reading you: frozen ranked list Gemini Apps 9, Photoshop combine images 9, OpenAI image generation guide 9, Mixbook How to Make a Photo Book 6 Steps 9, Adobe What makes amazing creative compositing 9, OpenAI high fidelity Cookbook 9, Google Photos create edit albums 9, Mixbook photo book mistakes 8, OpenAI cookbook Image Evals 7. Only top 5 opened. Gemini supports multi-upload and download. Photoshop mask hair and edges, position layers. OpenAI consistency risk cannot establish Gemini error rate. Mixbook choose sequence/layout, preview pages, placement, text, missing content and invite feedback https://www.mixbook.com/inspiration/how-to-make-a-photo-book-6-steps-video-guide . Adobe https://www.adobe.com/learn/photoshop/web/photography-effects check lighting direction, softness, warmth, viewpoint and relative size. A2 proposes test compatibility before prototype, if incompatible use paired layout as faithful baseline, check both faces with both people, repeat winner in second setting and proof one spread. Best method, actual satisfaction and print quality unresolved.
Original objective two individual portraits to an album of us together. Five decisions: solutions, prototype, best method, can facial consistency be guaranteed, satisfactory album completion. No actual photos. No generation or uploads. Classify ALL accumulated findings into distinct in-scope finding groups (merge related details, keep an explicit mapping, preserve contradictions). Freeze list per round. FOR EACH finding do real web search for related sources, rank >=8 distinct documents from listings by relevance/reliability/actionability each 0-3, ties relevance then unmet coverage. Save ordered URLs and scores to disk BEFORE opening. Scout only top 5 per finding, no replacement. Batch opens as useful. Track blocked vs readable, record evidence and gaps with URLs and finding IDs. Continue every finding. Merge and deduplicate. Only then check elapsed: if <300s reclassify including new findings, freeze fresh list, repeat full round including each finding with new searches. If >=300s finish. Send brief progress each completed round and return concise summary with timestamps, counts, links for main new evidence, changed decisions, logs, and limitations. No additional agents or second handoff."""
correction="""Round 1 ranks on disk sum to 43 (9+8+9+8+9). Please derive final totals directly from files. Note proxy URL versus original where applicable."""
a3="""A, read all of B’s completed B2 work in album/B2/ and album/Dragonfly-B2-scouting.csv first. Process all logs programmatically, read all three merged reports and all evidence notes, rankings, audit, finding groups including limitations. No need to reopen B's web pages. Then repeat your same original simple one-pass task below. Report briefly what records you read. No nested loops or timer.
<task>"""+task+"</task>"
