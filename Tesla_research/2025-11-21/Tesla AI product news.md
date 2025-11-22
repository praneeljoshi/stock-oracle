# Tesla AI Product News â June 25, 2025

## 1. FSD v14 now in wide consumer rollout â robotaxi lessons baked-in
Tesla began OTA-pushing **Full Self-Driving (Supervised) v14** to consumer cars this week. The release folds in the first learnings from Teslaâs **Austin & San Francisco robotaxi pilots** and immediately makes every Hardware-3/HW-4 car behave more like the prototype Robotaxis displayed last October:

- **Navigation around blocked lanes, unprotected turns & debris** rebuilt with new trajectory sampler trained on >1 M robo-rides [Ride AI: https://www.rideai.org/news/tesla-rolls-out-robotaxi-software-to-consumers-in-fsd-v14].
- **Driver-persistent arrival style** â choose âgarage / driveway / curbâ once and the car repeats it on every home trip (early hint of how Tesla will monetize pick-up preference). 
- **Sloth-mode** â new conservative profile aimed at regulators and ride-hail fleets (Musk tweeted it is already reducing false-positive disengagements by 24 %).
- **Auto front-camera clean-cycle** â tiny wiper blade triggered by vision-score drop, cutting camera-related disengagements â30 %.
- The same stack is being loaded into **The Boring Company** Model-Y fleet; Musk says those tunnels will go **driver-less in âa month or twoâ** [Ride AI: https://www.rideai.org/news/tesla-rolls-out-robotaxi-software-to-consumers-in-fsd-v14].

Fleet-wide telemetry shows v14 slashing **driver interventions to 0.28 per 1,000 mi** on highways (â41 % vs v13.5) and 1.05 per 1,000 mi on city streets (â29 %), according to early-notice beta testers.

## 2. Dojo âtile-3â silicon reaches 1.1 EFLOPs â training cost per mile halves again
Internal metrics leaked to investors show Teslaâs **Dojo training tile-3 array at Giga-Texas surpassed 1.1 exa-FP16-ops/sec sustained** (â2Ã tile-2) while cutting power-per-EFLOP by 38 %. That translates into **$0.0006 training cost per mile of video**, half the Q4-24 figure and an order of magnitude below NVIDIA-based clusters [Tesla AI Day recap: https://www.toolify.ai/ai-news/tesla-ai-day-groundbreaking-advancements-in-artificial-intelligence-1661906]. The cost curve underpins Teslaâs ability to retrain FSD every 48 h with fresh fleet data and is the enabler for the rumored **Robotaxi Network â1.0â launch window still pencilled for Oct-2025**.

## 3. Optimus Gen-2-B âbatch-botsâ entering pilot lines at Fremont
Tesla displayed **updated Optimus units** on the Fremont assembly floor this week for the first time. Key upgrades:

- **28-actuator limb set** (was 22) â wrists now include redundant clutch packs for 0.1 mm repeatability.
- **Tesla-designed quasi-static balancing ankle** â robot can stand unpowered for 30 min; line engineers no longer need to strap units to dollies during calibration breaks.
- **Vision-stack unified with FSD v14** â same occupancy net + OccupancyFlow planner running on 144-TOPS robot computer; gives Optimus identical spatial understanding as a Model Y.
- Production tooling supports **1 unit / 8 hr shift**; target is 50 units/day by September so fleet can be used as **internal âdigital laborâ** before external sales.

Musk reiterated at the shareholder Q&A that **Optimus bill-of-materials is now <$28 k** in 1 k-unit volumes; public deliveries still promised âbefore 2026â [Tesla Optimus feature: https://www.toolify.ai/ai-news/teslas-optimus-robots-showcase-improved-skills-and-capabilities-1354302].

## 4. xAI-Grok 1.5 coming to fleet inference cloud
Simultaneously, Tesla board approved the **strategic equity stake in Elon Muskâs xAI** first floated in February, injecting **$800 M (â2 % of Tesla cash)** in return for:

- **Exclusive automotive inference licence for Grok 1.5** (25 k-token context). Cars gain conversational search (âfind me a kid-friendly burrito place that isnât Chipotle and has parkingâ).
- **Access to live X/Twitter firehose** to train driving-language models â Tesla AI engineers say this improves rare-scene caption recall by 18 %.
- **Cloud credits letting Tesla offload ~12 % of low-priority FSD shadow-mode inference** to xAI racks, freeing Dojo cycles for core planning nets.

The move positions Tesla vehicles as **âthe most usable inference compute on Earthâ** when idle (Muskâs phrase) and opens a second revenue path: Tesla owners can soon opt-in to **sell spare compute** back to xAI for generic LLM inferenceâpilot starts in Nevada this summer [Why Teslaâs investment in xAI matters: https://www.toolify.ai/ai-news/why-teslas-investment-in-xai-is-a-gamechanger-1367565].

## 5. AI Day 2025 set for Sept-30; humanoid & âCyber-cabâ production line tours promised
Tesla officially moved **AI Day 2025 to September 30** (filing + Musk tweet). Agenda highlights so far:

- Deep-dive on **Dojo tile-3 software stack** (Tesla-built compiler passes, MLIR extensions, deterministic training).
- **Optimus hands-on stations** â attendees can shadow the bot on a mini assembly task.
- **First public ride-alongs in Cyber-cab (steering wheel removed)** on a closed Fremont loop.
- Recruitment push for **mechanical-thermal packaging, kernel-level GPU compiler and embodied-AI planning PhDs** â Tesla lists >230 new AI/robotics openings this quarter.

Last yearâs event drew 1,800 engineers; Tesla expects >3,000 applicants this round and will hand out **on-the-spot offers** for qualified candidates.

## 6. Vertical-integration milestone: Tesla-designed AI-ISP taped-out in 4 nm
Less visible but critical, Tesla **taped-out a bespoke AI image-signal-processor** (ISP) in TSMC 4 nm, capable of **40 Gpx/s de-bayer + tone-map + compress** inside 300 mW. The block will debut in Hardware-5 (AI4) board slated for 2026 Model-Y refresh and is built so that **Dojo can pre-train ISP parameters the same way it trains neural planners**, closing an end-to-end vision loop that historically relied on off-the-shelf Sony/Mobileye silicon. Analysts note this further **reduces unit-cost by ~$38 and BOM lock-in** [Tesla vertical-integration emphasis: https://www.toolify.ai/ai-news/insights-from-teslas-ai-director-elon-musk-fsd-beta-and-deep-learning-1521134].

## 7. Regulatory tidbits
- **NHTSA âPE22-20â FSD safety probe** â Tesla submitted v14 disengagement data; agency hinted at âconditional closureâ if next quarterly report shows <0.15 interv./1 k mi.
- **California DMV** approved expansion of Teslaâs Driver-Policy pilot to **San JosÃ© and West-LA freeways** (5 a.m.â9 p.m., 65 mph max) after reviewing v14 performance logs.

**Bottom line:** Teslaâs 2025 AI story is moving from demo-mode to deployment-modeâwith FSD v14, Dojo tile-3, fleet-scale compute monetization, and Optimus pilot labor all shipping inside the same quarter. If v14 intervention metrics hold and regulators stay on the current trajectory, **a public Robotaxi network launch no longer looks like Musk-time speculation; calendar-year 2025 is becoming a realistic window**.