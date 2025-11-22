# Meta AI Releases Segment Anything Model 3 (SAM 3) for Promptable Concept Segmentation in Images and Videos

**URL**: https://www.marktechpost.com/2025/11/20/meta-ai-releases-segment-anything-model-3-sam-3-for-promptable-concept-segmentation-in-images-and-videos/

**Author**: Asif Razzaq

**Published**: 2025-11-20T00:00:00.000Z

![Image](http://www.marktechpost.com/wp-content/uploads/2025/11/blog-banner-3-1-1024x731.png)

---

[Discord](https://pxl.to/ivxz41s)[Linkedin](https://www.linkedin.com/company/marktechpost/?viewAsMember=true)[Reddit](https://www.reddit.com/r/machinelearningnews/)[Twitter](https://twitter.com/Marktechpost)

- [Home](https://www.marktechpost.com/)
- [Open Source/Weights](https://www.marktechpost.com/category/technology/open-source/)
- [Enterprise AI](https://www.marktechpost.com/category/editors-pick/enterprise-ai/)
- [Robotics](https://www.marktechpost.com/category/robotics/)
- [AI Agents](https://www.marktechpost.com/category/editors-pick/ai-agents/)
- [MCP](https://www.marktechpost.com/category/editors-pick/model-context-protocol-mcp/)
- [Tutorials](https://www.marktechpost.com/category/tutorials/)
- [Voice AI](https://www.marktechpost.com/category/technology/artificial-intelligence/voice-ai/)
- [Sponsorship](https://calendly.com/marktechpost/marktechpost-promotion-call)

Search

[NewsHub](https://www.marktechpost.com/)

[NewsHub](https://www.marktechpost.com/)

[Premium Content](https://www.marktechpost.com/www.marktechpost.com)

[Read our exclusive articles](https://www.marktechpost.com/www.marktechpost.com)

[Facebook](https://www.marktechpost.com/www.marktechpost.com)

[Instagram](https://www.marktechpost.com/www.marktechpost.com)

[Twitter](https://www.marktechpost.com/www.marktechpost.com)

- [Home](https://www.marktechpost.com/)
- [Open Source/Weights](https://www.marktechpost.com/category/technology/open-source/)
- [Enterprise AI](https://www.marktechpost.com/category/editors-pick/enterprise-ai/)
- [Robotics](https://www.marktechpost.com/category/robotics/)
- [AI Agents](https://www.marktechpost.com/category/editors-pick/ai-agents/)
- [MCP](https://www.marktechpost.com/category/editors-pick/model-context-protocol-mcp/)
- [Tutorials](https://www.marktechpost.com/category/tutorials/)
- [Voice AI](https://www.marktechpost.com/category/technology/artificial-intelligence/voice-ai/)
- [Sponsorship](https://calendly.com/marktechpost/marktechpost-promotion-call)

[NewsHub](https://www.marktechpost.com/)

Search

- [Home](https://www.marktechpost.com/)
- [Open Source/Weights](https://www.marktechpost.com/category/technology/open-source/)
- [Enterprise AI](https://www.marktechpost.com/category/editors-pick/enterprise-ai/)
- [Robotics](https://www.marktechpost.com/category/robotics/)
- [AI Agents](https://www.marktechpost.com/category/editors-pick/ai-agents/)
- [MCP](https://www.marktechpost.com/category/editors-pick/model-context-protocol-mcp/)
- [Tutorials](https://www.marktechpost.com/category/tutorials/)
- [Voice AI](https://www.marktechpost.com/category/technology/artificial-intelligence/voice-ai/)
- [Sponsorship](https://calendly.com/marktechpost/marktechpost-promotion-call)

[Home](https://www.marktechpost.com/)[Tech News](https://www.marktechpost.com/category/tech-news/)[AI Paper Summary](https://www.marktechpost.com/category/tech-news/ai-paper-summary/)Meta AI Releases Segment Anything Model 3 (SAM 3) for Promptable Concept...

- [Tech News](https://www.marktechpost.com/category/tech-news/)
- [AI Paper Summary](https://www.marktechpost.com/category/tech-news/ai-paper-summary/)
- [Technology](https://www.marktechpost.com/category/technology/)
- [AI Shorts](https://www.marktechpost.com/category/technology/ai-shorts/)
- [Artificial Intelligence](https://www.marktechpost.com/category/technology/artificial-intelligence/)
- [Applications](https://www.marktechpost.com/category/technology/artificial-intelligence/applications/)
- [Computer Vision](https://www.marktechpost.com/category/technology/artificial-intelligence/computer-vision/)
- [Editors Pick](https://www.marktechpost.com/category/editors-pick/)
- [New Releases](https://www.marktechpost.com/category/editors-pick/new-releases/)
- [Open Source](https://www.marktechpost.com/category/technology/open-source/)
- [Staff](https://www.marktechpost.com/category/editors-pick/staff/)
- [Uncategorized](https://www.marktechpost.com/category/uncategorized/)

How do you reliably find, segment and track every instance of any concept across large image and video collections using simple prompts? Meta AI Team has just released Meta Segment Anything Model 3, or SAM 3, an open-sourced unified foundation model for promptable segmentation in images and videos that operates directly on visual concepts instead of only pixels. It detects, segments and tracks objects from both text prompts and visual prompts such as points, boxes and masks. Compared with SAM 2, SAM 3 can exhaustively find all instances of an open vocabulary concept, for example every ‘red baseball cap’ in a long video, using a single model.

### **From Visual Prompts to Promptable Concept Segmentation**

Earlier SAM models focused on interactive segmentation. A user clicked or drew a box and the model produced a single mask. That workflow did not scale to tasks where a system must find all instances of a concept across large image or video collections. SAM 3 formalizes Promptable Concept Segmentation (PCS), which takes concept prompts and returns instance masks and stable identities for every matching object in images and videos.

Concept prompts combine short noun phrases with visual exemplars. The model supports detailed phrases such as ‘yellow school bus’ or ‘player in red’ and can also use exemplar crops as positive or negative examples. Text prompts describe the concept, while exemplar crops help disambiguate fine grained visual differences. SAM 3 can also be used as a vision tool inside multimodal large language models that generate longer referring expressions and then call SAM 3 with distilled concept prompts.

https://ai.meta.com/blog/segment-anything-model-3/?

### **Architecture, Presence Token and Tracking Design**

The SAM 3 model has 848M parameters and consists of a detector and a tracker that share a single vision encoder. The detector is a DETR based architecture that is conditioned on three inputs, text prompts, geometric prompts and image exemplars. This separates the core image representation from the prompting interfaces and lets the same backbone serve many segmentation tasks.

A key change in SAM 3 is the presence token. This component predicts whether each candidate box or mask actually corresponds to the requested concept. It is especially important when the text prompts describe related entities, such as ‘a player in white’ and ‘a player in red’. The presence token reduces confusion between such prompts and improves open vocabulary precision. Recognition, meaning classifying a candidate as the concept, is decoupled from localization, meaning predicting the box and mask shape.

For video, SAM 3 reuses the transformer encoder decoder tracker from SAM 2, but connects it tightly to the new detector. The tracker propagates instance identities across frames and supports interactive refinement. The decoupled detector and tracker design minimizes task interference, scales cleanly with more data and concepts, and still exposes an interactive interface similar to earlier Segment Anything models for point based refinement.

https://ai.meta.com/research/publications/sam-3-segment-anything-with-concepts/

### **SA-Co Dataset and Benchmark Suite**

To train and evaluate Promptable Concept Segmentation (PCS), Meta introduces the SA-Co family of datasets and benchmarks. The SA-Co benchmark contains 270K unique concepts, which is more than 50 times the number of concepts in previous open vocabulary segmentation benchmarks. Every image or video is paired with noun phrases and dense instance masks for all objects that match each phrase, including negative prompts where no objects should match.

The associated data engine has automatically annotated more than 4M unique concepts, which makes SA-Co the largest high quality open vocabulary segmentation corpus as mentioned by Meta. The engine combines large ontologies with automated checks and supports hard negative mining, for example phrases that are visually similar but semantically distinct. This scale is essential for learning a model that can respond robustly to diverse text prompts in real world scenes.

### **Image and Video Performance**

On the SA-Co image benchmarks, SAM 3 reaches between 75 percent and 80 percent of human performance measured with the cgF1 metric. Competing systems such as OWLv2, DINO-X and Gemini 2.5 lag significantly behind. For example, on SA-Co Gold box detection, SAM 3 reports cgF1 of 55.7, while OWLv2 reaches 24.5, DINO-X reaches 22.5 and Gemini 2.5 reaches 14.4. This shows that a single unified model can outperform specialized detectors on open vocabulary segmentation.

In videos, SAM 3 is evaluated on SA-V, YT-Temporal 1B, SmartGlasses, LVVIS and BURST. On SA-V test it reaches 30.3 cgF1 and 58.0 pHOTA. On YT-Temporal 1B test it reaches 50.8 cgF1 and 69.9 pHOTA. On SmartGlasses test it reaches 36.4 cgF1 and 63.6 pHOTA, while on LVVIS and BURST it reaches 36.3 mAP and 44.5 HOTA respectively. These results confirm that a single architecture can handle both image PCS and long horizon video tracking.

https://ai.meta.com/research/publications/sam-3-segment-anything-with-concepts/

### **SAM 3 as a Data-Centric Benchmarking Opportunity for Annotation Platforms**

For data-centric platforms like Encord, SAM 3 is a natural next step after their existing integrations of SAM and SAM 2 for auto-labeling and video tracking, which already let customers auto-annotate more than 90 percent of images with high mask accuracy using foundation models inside Encord’s QA driven workflows. Similar platforms such as CVAT, SuperAnnotate and Picsellia are standardizing on Segment Anything style models for zero shot labeling, model in the loop annotation and MLOps pipelines. SAM 3’s promptable concept segmentation and unified image video tracking create clear editorial and benchmarking opportunities here, for example, quantifying label cost reductions and quality gains when Encord like stacks move from SAM 2 to SAM 3 in dense video datasets or multimodal settings.

### **Key Takeaways**

1. SAM 3 unifies image and video segmentation into a single 848M parameter foundation model that supports text prompts, exemplars, points and boxes for Promptable Concept Segmentation.
2. The SA-Co data engine and benchmark introduce about 270K evaluated concepts and over 4M automatically annotated concepts, making SAM 3’s training and evaluation stack one of the largest open vocabulary segmentation resources available.
3. SAM 3 substantially outperforms prior open vocabulary systems, reaching around 75 to 80 percent of human cgF1 on SA Co and more than doubling OWLv2 and DINO-X on key SA-Co Gold detection metrics.
4. The architecture decouples a DETR based detector from a SAM 2 style video tracker with a presence head, enabling stable instance tracking across long videos while keeping interactive SAM style refinement.

### **Editorial Comments**

SAM 3 advances Segment Anything from Promptable Visual Segmentation to Promptable Concept Segmentation in a single 848M parameter model that unifies image and video. It leverages the SA-Co benchmark with about 270K evaluated concepts and over 4M automatically annotated concepts to approximate 75 to 80 percent of human performance on cgF1. The decoupled DETR based detector and SAM 2 style tracker with a presence head makes SAM 3 a practical vision foundation model for agents and products. Overall, SAM 3 is now a reference point for open vocabulary segmentation at production scale.

Check out the **[Paper](https://ai.meta.com/research/publications/sam-3-segment-anything-with-concepts/), [Repo](https://github.com/facebookresearch/sam3) and [Model Weights](https://huggingface.co/facebook/sam3)**. Feel free to check out our **[GitHub Page for Tutorials, Codes and Notebooks](https://github.com/Marktechpost/AI-Tutorial-Codes-Included)**. Also, feel free to follow us on **[Twitter](https://x.com/intent/follow?screen_name=marktechpost)** and don’t forget to join our **[100k+ ML SubReddit](https://www.reddit.com/r/machinelearningnews/)** and Subscribe to **[our Newsletter](https://www.aidevsignals.com/)**. Wait! are you on telegram? **[now you can join us on telegram as well.](https://t.me/machinelearningresearchnews)**

##### [Asif Razzaq](https://www.marktechpost.com/author/6flvq/)

[Website](http://www.marktechpost.com) \| [\+ postsBio](https://www.marktechpost.com/www.marktechpost.com)

Asif Razzaq is the CEO of Marktechpost Media Inc.. As a visionary entrepreneur and engineer, Asif is committed to harnessing the potential of Artificial Intelligence for social good. His most recent endeavor is the launch of an Artificial Intelligence Media Platform, Marktechpost, which stands out for its in-depth coverage of machine learning and deep learning news that is both technically sound and easily understandable by a wide audience. The platform boasts of over 2 million monthly views, illustrating its popularity among audiences.

- Asif Razzaq



https://www.marktechpost.com/author/6flvq/





[How to Build a Fully Offline Multi-Tool Reasoning Agent with Dynamic Planning, Error Recovery, and Intelligent Function Routing](https://www.marktechpost.com/2025/11/20/how-to-build-a-fully-offline-multi-tool-reasoning-agent-with-dynamic-planning-error-recovery-and-intelligent-function-routing/)

- Asif Razzaq



https://www.marktechpost.com/author/6flvq/





[An Implementation of a Comprehensive Empirical Framework for Benchmarking Reasoning Strategies in Modern Agentic AI Systems](https://www.marktechpost.com/2025/11/19/an-implementation-of-a-comprehensive-empirical-framework-for-benchmarking-reasoning-strategies-in-modern-agentic-ai-systems/)

- Asif Razzaq



https://www.marktechpost.com/author/6flvq/





[How to Build an Agentic Deep Reinforcement Learning System with Curriculum Progression, Adaptive Exploration, and Meta-Level UCB Planning](https://www.marktechpost.com/2025/11/18/how-to-build-an-agentic-deep-reinforcement-learning-system-with-curriculum-progression-adaptive-exploration-and-meta-level-ucb-planning/)

- Asif Razzaq



https://www.marktechpost.com/author/6flvq/





[Uni-MoE-2.0-Omni: An Open Qwen2.5-7B Based Omnimodal MoE for Text, Image, Audio and Video Understanding](https://www.marktechpost.com/2025/11/17/uni-moe-2-0-omni-an-open-qwen2-5-7b-based-omnimodal-moe-for-text-image-audio-and-video-understanding/)


[🙌 Follow MARKTECHPOST: Add us as a preferred source on Google.](https://www.google.com/preferences/source?q=MARKTECHPOST.com)

#### [RELATED ARTICLES](https://www.marktechpost.com/www.marktechpost.com) [MORE FROM AUTHOR](https://www.marktechpost.com/www.marktechpost.com)

### [Allen Institute for AI (AI2) Introduces Olmo 3: An Open Source 7B and 32B LLM Family Built on the Dolma 3 and Dolci Stack](https://www.marktechpost.com/2025/11/20/allen-institute-for-ai-ai2-introduces-olmo-3-an-open-source-7b-and-32b-llm-family-built-on-the-dolma-3-and-dolci-stack/)

### [How to Build a Fully Offline Multi-Tool Reasoning Agent with Dynamic Planning, Error Recovery, and Intelligent Function Routing](https://www.marktechpost.com/2025/11/20/how-to-build-a-fully-offline-multi-tool-reasoning-agent-with-dynamic-planning-error-recovery-and-intelligent-function-routing/)

### [vLLM vs TensorRT-LLM vs HF TGI vs LMDeploy, A Deep Technical Comparison for Production LLM Inference](https://www.marktechpost.com/2025/11/19/vllm-vs-tensorrt-llm-vs-hf-tgi-vs-lmdeploy-a-deep-technical-comparison-for-production-llm-inference/)

### [OpenAI Debuts GPT-5.1-Codex-Max, a Long-Horizon Agentic Coding Model With Compaction for Multi-Window Workflows](https://www.marktechpost.com/2025/11/19/openai-debuts-gpt-5-1-codex-max-a-long-horizon-agentic-coding-model-with-compaction-for-multi-window-workflows/)

### [Google Antigravity Makes the IDE a Control Plane for Agentic Coding](https://www.marktechpost.com/2025/11/19/google-antigravity-makes-the-ide-a-control-plane-for-agentic-coding/)

### [An Implementation of a Comprehensive Empirical Framework for Benchmarking Reasoning Strategies in Modern Agentic AI Systems](https://www.marktechpost.com/2025/11/19/an-implementation-of-a-comprehensive-empirical-framework-for-benchmarking-reasoning-strategies-in-modern-agentic-ai-systems/)

### [Allen Institute for AI (AI2) Introduces Olmo 3: An Open Source 7B and 32B...](https://www.marktechpost.com/2025/11/20/allen-institute-for-ai-ai2-introduces-olmo-3-an-open-source-7b-and-32b-llm-family-built-on-the-dolma-3-and-dolci-stack/)

[Michal Sutter](https://www.marktechpost.com/author/michal-sutter/)-November 20, 2025[0](https://www.marktechpost.com/2025/11/20/allen-institute-for-ai-ai2-introduces-olmo-3-an-open-source-7b-and-32b-llm-family-built-on-the-dolma-3-and-dolci-stack/#respond)

Allen Institute for AI (AI2) is releasing Olmo 3 as a fully open model family that exposes the entire 'model flow', from raw data...

### [How to Build a Fully Offline Multi-Tool Reasoning Agent with Dynamic Planning, Error Recovery,...](https://www.marktechpost.com/2025/11/20/how-to-build-a-fully-offline-multi-tool-reasoning-agent-with-dynamic-planning-error-recovery-and-intelligent-function-routing/)

[Asif Razzaq](https://www.marktechpost.com/author/6flvq/)-November 20, 2025[0](https://www.marktechpost.com/2025/11/20/how-to-build-a-fully-offline-multi-tool-reasoning-agent-with-dynamic-planning-error-recovery-and-intelligent-function-routing/#respond)

In this tutorial, we explore how to build a fully offline, multi-step reasoning agent that uses the Instructor library to generate structured outputs and...

### [vLLM vs TensorRT-LLM vs HF TGI vs LMDeploy, A Deep Technical Comparison for Production...](https://www.marktechpost.com/2025/11/19/vllm-vs-tensorrt-llm-vs-hf-tgi-vs-lmdeploy-a-deep-technical-comparison-for-production-llm-inference/)

[Michal Sutter](https://www.marktechpost.com/author/michal-sutter/)-November 19, 2025[0](https://www.marktechpost.com/2025/11/19/vllm-vs-tensorrt-llm-vs-hf-tgi-vs-lmdeploy-a-deep-technical-comparison-for-production-llm-inference/#respond)

Production LLM serving is now a systems problem, not a generate() loop. For real workloads, the choice of inference stack drives your tokens per...

### [OpenAI Debuts GPT-5.1-Codex-Max, a Long-Horizon Agentic Coding Model With Compaction for Multi-Window Workflows](https://www.marktechpost.com/2025/11/19/openai-debuts-gpt-5-1-codex-max-a-long-horizon-agentic-coding-model-with-compaction-for-multi-window-workflows/)

[Michal Sutter](https://www.marktechpost.com/author/michal-sutter/)-November 19, 2025[0](https://www.marktechpost.com/2025/11/19/openai-debuts-gpt-5-1-codex-max-a-long-horizon-agentic-coding-model-with-compaction-for-multi-window-workflows/#respond)

OpenAI has introduced GPT-5.1-Codex-Max, a frontier agentic coding model designed for long running software engineering tasks that span millions of tokens and multi hour...

### [Google Antigravity Makes the IDE a Control Plane for Agentic Coding](https://www.marktechpost.com/2025/11/19/google-antigravity-makes-the-ide-a-control-plane-for-agentic-coding/)

[Michal Sutter](https://www.marktechpost.com/author/michal-sutter/)-November 19, 2025[0](https://www.marktechpost.com/2025/11/19/google-antigravity-makes-the-ide-a-control-plane-for-agentic-coding/#respond)

Google has introduced Antigravity as an agentic development platform that sits on top of Gemini 3. It is not only an autocomplete layer, it...

### [An Implementation of a Comprehensive Empirical Framework for Benchmarking Reasoning Strategies in Modern Agentic...](https://www.marktechpost.com/2025/11/19/an-implementation-of-a-comprehensive-empirical-framework-for-benchmarking-reasoning-strategies-in-modern-agentic-ai-systems/)

[Asif Razzaq](https://www.marktechpost.com/author/6flvq/)-November 19, 2025[0](https://www.marktechpost.com/2025/11/19/an-implementation-of-a-comprehensive-empirical-framework-for-benchmarking-reasoning-strategies-in-modern-agentic-ai-systems/#respond)

In this tutorial, we dive deep into how we systematically benchmark agentic components by evaluating multiple reasoning strategies across diverse tasks. We explore how...

### [How to Build an Agentic Deep Reinforcement Learning System with Curriculum Progression, Adaptive Exploration,...](https://www.marktechpost.com/2025/11/18/how-to-build-an-agentic-deep-reinforcement-learning-system-with-curriculum-progression-adaptive-exploration-and-meta-level-ucb-planning/)

[Asif Razzaq](https://www.marktechpost.com/author/6flvq/)-November 18, 2025[0](https://www.marktechpost.com/2025/11/18/how-to-build-an-agentic-deep-reinforcement-learning-system-with-curriculum-progression-adaptive-exploration-and-meta-level-ucb-planning/#respond)

In this tutorial, we build an advanced agentic Deep Reinforcement Learning system that guides an agent to learn not only actions within an environment...

### [xAI’s Grok 4.1 Pushes Toward Higher Emotional Intelligence, Lower Hallucinations and Tighter Safety Controls](https://www.marktechpost.com/2025/11/18/xais-grok-4-1-pushes-toward-higher-emotional-intelligence-lower-hallucinations-and-tighter-safety-controls/)

[Michal Sutter](https://www.marktechpost.com/author/michal-sutter/)-November 18, 2025[0](https://www.marktechpost.com/2025/11/18/xais-grok-4-1-pushes-toward-higher-emotional-intelligence-lower-hallucinations-and-tighter-safety-controls/#respond)

How do you build an AI assistant that feels emotionally intelligent and reliable to humans, instead of just making a bigger model? Meet Grok...

### [Google’s Gemini 3 Pro turns sparse MoE and 1M token context into a practical...](https://www.marktechpost.com/2025/11/18/googles-gemini-3-pro-turns-sparse-moe-and-1m-token-context-into-a-practical-engine-for-multimodal-agentic-workloads/)

[Maxime Mommessin](https://www.marktechpost.com/author/maximemommessin/)-November 18, 2025[0](https://www.marktechpost.com/2025/11/18/googles-gemini-3-pro-turns-sparse-moe-and-1m-token-context-into-a-practical-engine-for-multimodal-agentic-workloads/#respond)

How do we move from language models that only answer prompts to systems that can reason over million token contexts, understand real world signals,...

### [Uni-MoE-2.0-Omni: An Open Qwen2.5-7B Based Omnimodal MoE for Text, Image, Audio and Video Understanding](https://www.marktechpost.com/2025/11/17/uni-moe-2-0-omni-an-open-qwen2-5-7b-based-omnimodal-moe-for-text-image-audio-and-video-understanding/)

[Asif Razzaq](https://www.marktechpost.com/author/6flvq/)-November 17, 2025[0](https://www.marktechpost.com/2025/11/17/uni-moe-2-0-omni-an-open-qwen2-5-7b-based-omnimodal-moe-for-text-image-audio-and-video-understanding/#respond)

How do you build one open model that can reliably understand text, images, audio and video while still running efficiently? A team of researchers...

[Discord](https://pxl.to/ivxz41s)[Linkedin](https://www.linkedin.com/company/marktechpost/?viewAsMember=true)[Reddit](https://www.reddit.com/r/machinelearningnews/)[Twitter](https://twitter.com/Marktechpost)

- [miniCON Event 2025](https://pxl.to/hki7r39)
- [Download](https://www.marktechpost.com/download/)
 - [AI Magazine/Report](https://www.marktechpost.com/ai-magazine/)
- [Privacy & TC](https://www.marktechpost.com/privacy-policy/)
- [Cookie Policy](https://www.marktechpost.com/cookie-policy/)
- [🐝 Partnership and Promotion](https://calendly.com/marktechpost/marktechpost-promotion-call)

© Copyright Reserved @2025 Marktechpost AI Media Inc

Loading Comments...

Write a Comment...

Email (Required)Name (Required)Website