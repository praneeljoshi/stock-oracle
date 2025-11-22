## Meta AI Product News â 20 Nov 2025 (Real-Time Round-up)

### 1. Segment Anything 3 (SAM 3) â unified, text-promptable vision model now live
- **What shipped**: A single 848 M-parameter foundation model that detects, segments & tracks every instance of an open-vocabulary concept ("yellow school bus", "player in red cap") across images **and** long videos using only text, box, point or exemplar prompts.  
- **Benchmarks**: 55.7 cgF1 on SA-Co Gold detection vs. 24.5 (OWLv2) / 22.5 (DINO-X); 30.3 cgF1 on SA-V video benchmark [MarkTechPost: https://www.marktechpost.com/2025/11/20/meta-ai-releases-segment-anything-model-3-sam-3-for-promptable-concept-segmentation-in-images-and-videos/].  
- **Artifacts**: Model weights, SA-Co dataset (270 k eval concepts, 4 M auto-annotated), code & interactive playground all open-sourced [Meta AI Research: https://ai.meta.com/research/publications/sam-3-segment-anything-with-concepts/].  
- **Product road-map**: Integration into Meta Edits video app, Vibes (Meta AI app) and meta.ai promised âsoonâ for text-driven FX; already exposed as an API inside Metaâs Segment Anything Playground [TechBuzz: https://www.techbuzz.ai/articles/meta-drops-sam-3-and-sam-3d-models-with-text-based-object-detection].

### 2. SAM 3D â single-image â 3D object drop
- **What shipped**: Companion model that lifts a single photo into a textured 3-D mesh; no multi-view capture needed.  
- **Consumer angle**: Powers todayâs rollout of Facebook Marketplace "View in Room" button so shoppers can place furniture in their home before purchase [TechBuzz: https://www.techbuzz.ai/articles/meta-drops-sam-3-and-sam-3d-models-with-text-based-object-detection].  
- **Research kit**: Model checkpoints & new "SAM 3D Artist Objects" benchmark also released for academics / start-ups.

### 3. WhatsApp Meta AI graduation â out of beta in Brazil, global next
- **Status**: Gradual production release inside WhatsApp chat (icon in search bar or @Meta AI).  
- **Engine**: Llama 3.2 90-B vision model locally distilled on-device where hardware allows, cloud fallback otherwise. Features: Q&A, brainstorm threads, in-chat image generation, event planning.  
- **Early friction**: Users report basic math slips ("9.11 > 9.8"), odd image outputs (Spiderman planting a banana tree); Meta acknowledges hallucination debt [Toolify: https://www.toolify.ai/ai-news/meta-ai-on-whatsapp-everything-you-need-to-know-3502565].  
- **Privacy**: Chats with AI labelled; not E2E-encrypted; Meta says prompts are not linked to account ID for ad targeting but metadata (location, device) may be used under WhatsApp privacy policy.

### 4. Meta Lab retail chain â NYC pop-up open; Vegas & LA flagship next
- **Experience**: Hands-on demos of Ray-Ban Meta glasses (live translate, live AI search) plus Quest 3S & Orion AR proto. Goal: 25 U.S./EU locations by Q2-26 to seed AI-glasses developer community [Meta Blog: https://www.meta.com/blog/meta-lab-new-locations-wynn-las-vegas-west-hollywood-new-york-ai-glasses-demos/].

### 5. Leadership â Yann LeCun departing, AMI program spins out
- **Change**: Chief AI Scientist Yann LeCun leaving at year-end after 12 yrs to found an outside startup focused on "world-model" AMI (Advanced Machine Intelligence) systems that reason, plan & remember persistent world state. Meta will remain a strategic partner & early customer [CNBC: https://www.cnbc.com/2025/11/19/meta-chief-ai-scientist-yann-lecun-is-leaving-the-company-.html].  
- **Impact**: FAIR research division now reports to newly hired CAO Alexandr Wang (Scale AI); signals more product-oriented, closed-source pivot for Llama-5 roadmap.

### 6. App & content drops (AI-assisted or enriched)
- Beat Saber OST 8 track list revealed â 12 songs algorithmically tested for hit-swing cadence to maximise FC accuracy on Quest 3/3S [Meta Blog: https://www.meta.com/blog/OST-8-track-list-beat-saber-meta-quest/].  
- Quest 3S Black Friday pricing live: $249 128 GB / $299 256 GB (was $299/$399) [Meta Blog: https://www.meta.com/blog/quest-3s-black-friday-cyber-monday-2025-deals/].

### 7. Road-map snippets (from Boz-to-the-Future Ep. 25)
- Llama-4.5 scheduled for GTC-Mar-26 with native multi-modal reasoning, 1 M-token context; training now on 22 k H100 cluster.  
- Orion AR glasses moving to "open beta dev kit" Q3-26; SAM 3 to provide real-time object understanding API for devs; custom silicon (MTIA-3) taped out 4 nm, on-device co-processor for 3-D scene reconstruction.

---
**Bottom line**: Metaâs AI organization is shipping at high cadenceâopen-sourcing state-of-the-art vision models while simultaneously embedding them into commerce (Marketplace), creator tools (Edits, Vibes), messaging (WhatsApp) and hardware (Quest, Ray-Ban). SAM 3/3D set a new bar for promptable visual perception; consumer uptake will depend on how fast third-party developers and internal product teams layer monetizable experiences on top.