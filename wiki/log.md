# Wiki Log

> Append-only chronological log. Entry format: `## [YYYY-MM-DD] action | details`
## [2026-04-25] init | wiki initialized
## [2026-05-01] ingest | added papers/think-global-act-local-dual-scale | updated: concepts/topological-map, claims/dual-scale-graph-encoding-improves-vln
## [2026-05-02] /init: fan-in complete — 68 papers ingested
## [2026-05-02] ingest | spaact-spatially-activated-transition-learning
## [2026-05-02] ingest | world2minecraft-occupancy-driven-scene-construction
## [2026-05-02] ingest | three-step-nav-hierarchical-global-local
## [2026-05-02] ingest | walk-me-long-horizon-social-navigation
## [2026-05-02] ingest | where-did-go-wrong-failure-attribution
## [2026-05-02] ingest | freqcache-accelerating-embodied-vln
## [2026-05-02] ingest | asyncshield-edge-adapter-vla
## [2026-05-02] ingest | livevln-breaking-stop-go-loop
## [2026-05-02] ingest | deployable-embodied-vln-system
## [2026-05-02] ingest | instruction-state-semantic-understanding
## [2026-05-02] ingest | vision-language-navigation-uavs
## [2026-05-02] ingest | pokegym-long-horizon-benchmark
## [2026-05-02] ingest | motionscape-dynamic-uav-dataset
## [2026-05-02] ingest | worldmap-bootstrapping-world-models
## [2026-05-02] ingest | fsunav-fast-safe-universal-navigation
## [2026-05-02] ingest | sceneteract-agentic-affordances
## [2026-05-02] ingest | drive-nav-directional-reasoning
## [2026-05-02] ingest | language-conditioned-world-modeling
## [2026-05-02] ingest | omnivln-omnidirectional-3d-perception
## [2026-05-02] ingest | agentvln-agentic-vln
## [2026-05-02] ingest | asgardbench-interactive-planning
## [2026-05-02] ingest | sysnav-multi-level-cooperation
## [2026-05-02] ingest | reasonnavi-global-map-reasoning
## [2026-05-02] ingest | simworld-robotics
## [2026-05-02] ingest | urbannav
## [2026-05-02] ingest | msgnav-3d-scene-graphs
## [2026-05-02] ingest | div-nav-spatial-relationships
## [2026-05-02] ingest | singer-onboard-vln-drones
## [2026-05-02] ingest | film-nav-efficient-vlm-adaptation
## [2026-05-02] ingest | openmap-visual-language-mapping
## [2026-05-02] ingest | one-map-find-them-all
## [2026-05-02] ingest | towards-long-horizon-vln
## [2026-05-02] ingest | robohop-topological-navigation
## [2026-05-02] ingest | llm-grounder
## [2026-05-02] ingest | dual-anchoring-state-drift-vln
## [2026-05-02] analysis: field overview and convergence trends for vision-language navigation
## [2026-05-02] research: documented closed-loop FM-SG reasoning as core direction — 5 opportunities
## [2026-05-02] research: strategic plan for closed-loop FM-SG reasoning — 6-month roadmap
## [2026-05-02] research: essential reading list for closed-loop reasoning — prioritized by relevance
## [2026-05-02] reading: comprehensive reading plan for all 111 papers — 25-30 hour investment
## [2026-05-04] ingest | added papers/semi-parametric-topological-memory-navigation | updated: concepts/topological-map, concepts/semi-parametric-topological-memory (new), claims/topological-memory-without-metric-coordinates-enables (new), topics/vision-language-navigation
## [2026-05-04] edit | corrected vint-gnm edge direction (vint extends gnm, not the reverse) and reordered topological-map lineage table
## [2026-05-04] edit | corrected gnm-navfom edge direction (navfom inspired_by gnm, not the reverse), updated gnm cited_by, deduped 1 edge
## [2026-05-04] edit | added '2026 Landscape: Pure vs. Hybrid' table to concepts/topological-map and concepts/scene-graph showing how papers commit to one layer or both
## [2026-05-04] ideate | new idea: multi-resolution-scene-graph-unifying-topological (priority 4) | new claim: cross-layer-consistency-between-topological-semantic | linked to closed-loop-fm-sg-reasoning idea and HOV-SG paper
## [2026-05-04] edit | expanded papers/vint-foundation-model-visual-navigation Method section with detailed Section 4 long-horizon system (topological graph, diffusion subgoal proposal, heuristic h, planning loop, comparison vs. SPTM)
## [2026-05-04] edit | papers/vint-foundation-model-visual-navigation: added Implementation Notes subsection (parent pointers, open-set growth, NoMaD follow-up) — grounded in arxiv 2306.14846 Section 4 + Appendix B.3
## [2026-05-05] ingest | added papers/rapid-exploration-open-world-navigation-latent (RECON, CoRL 2021, importance 4) | created people/dhruv-shah | updated: concepts/topological-map, concepts/semi-parametric-topological-memory, papers/{vint,gnm,lm-nav,sptm}, claims/topological-memory-without-metric-coordinates-enables, topics/vision-language-navigation, people/sergey-levine | +6 graph edges
## [2026-05-05] ingest | added papers/ving-learning-open-world-navigation-visual (ViNG, ICRA 2021, importance 4) | updated: concepts/topological-map, concepts/semi-parametric-topological-memory, papers/{sptm,recon}, claims/topological-memory-without-metric-coordinates-enables, topics/vision-language-navigation, people/{shah,levine} | +4 graph edges
## [2026-05-05] ingest | added papers/viking-vision-based-kilometer-scale-navigation (ViKiNG, RSS 2022, importance 4) | updated: concepts/topological-map, concepts/semi-parametric-topological-memory, papers/{ving,recon,vint}, claims/topological-memory-without-metric-coordinates-enables, topics/vision-language-navigation, people/{shah,levine} | +5 graph edges
## [2026-05-05] edit | added sequential edges from same-group lineage: SG-Nav (NeurIPS 2024) → UniGoal (CVPR 2025) → GC-VLN (arXiv 2025) | regenerated graph-visualization.html
## [2026-05-05] edit | papers/ving-learning-open-world-navigation-visual: added Reading notes section distilling conversation — terminology trio (traversability/distance/dynamical distance), timestep-as-distance-unit, self-supervised label sources, Algorithm 1 P-training inconsistency, no-active-exploration clarification
## [2026-05-05] edit | papers/viking-vision-based-kilometer-scale-navigation: added Reading notes section — what o_w is and when it exists (training / final-goal check / existing graph nodes vs. unvisited subgoals in Ω); ViKiNG vs ViNT comparison table (latent-sample vs diffusion-image subgoals); ViNT footnote acknowledging optimization challenges with latent-space sampling
## [2026-05-05] edit | papers/{ving,viking,vint}: added 'no negative pairs / feasibility from generative model' clarification across the three papers — explains why ViNG needs D_- (offline graph + cross-trajectory edges) and why ViKiNG/ViNT don't (online graph + generative subgoal sampler producing feasible candidates by construction)
## [2026-05-05] ideate | new idea: goal-aware-unified-subgoal-proposal-beyond (priority 4, status: open) | new claim: random-subgoal-sampling-inefficient-structured-environments (confidence 0.5, status: proposed) | linked to closed-loop-fm-sg-reasoning, ViNT, ViKiNG | +3 graph edges
## [2026-05-05] edit | papers/semi-parametric-topological-memory-navigation: corrected R characterization (binary classifier with 2-way softmax, not [0,1] regressor); fixed Method's R-training section with paper-grounded specifics (ResNet-18 + 5-layer FC, ΔT=20 positives, M·ΔT=100 negatives, margin-gap discarded); added Reading notes section with lineage table SPTM→ViNG→ViKiNG/ViNT
## [2026-05-05] edit | papers/{recon,viking}: added 'RECON vs ViKiNG' comparison — full table on viking page (decoder outputs, prior usage, search regime, side info, deployment regime), conceptual summary on recon page (what ViKiNG kept vs added). Cross-linked.
## [2026-05-06] edit | expanded papers/gnm-general-navigation-model-drive-any with paper-grounded method/results/lineage details; corrected GNM->ViNT lineage wording
## [2026-05-06] edit | papers/gnm-general-navigation-model-drive-any: elaborated temporal vs static embodiment context using Section IV-B and Table V
## [2026-05-06] edit | READING_TRACKER: merged Added Later papers into Phase 1 and Phase 2 sections; updated counts
## [2026-05-06] edit | expanded papers/pushing-limits-cross-embodiment-learning-manipulation with paper-grounded method/results/transfer details
## [2026-05-06] edit | updated paper-summary skills: require connection/difference notes for mentioned wiki papers and graph updates
## [2026-05-06] edit | papers/pushing-limits-cross-embodiment-learning-manipulation: added connection/difference notes for GNM and ViNT
## [2026-05-06] Backfilled FSUNav, FiLM-Nav, and OpenMap from source PDFs; added instruction-to-instance-grounding concept and graph edges for VLM-as-brain, omni-modal goals, frontier fine-tuning, and visual-language mapping.
## [2026-05-06] Backfilled World2Minecraft, Towards Long-Horizon VLN, and PokeGym from TeX/PDF sources; added concepts for occupancy-driven scene construction, long-horizon VLN, and pure-visual game benchmarks.
## [2026-05-06] Patched Instruction-as-State/S-EGIU, DRIVE-Nav, and FreqCache with paper-grounded method/result details; added concepts for state-conditioned instruction understanding, direction-level frontier reasoning, and frequency-guided token caching; added graph edges for the new concepts and key predecessors.
## [2026-05-06] Patched SpaAct, ReasonNavi, and AsgardBench with paper-grounded details; added concepts for action-conditioned spatial transition learning, global map reasoning, and visually grounded interactive planning; updated omni-modal goal conditioning and graph edges.
## [2026-05-06] Patched UAV-VLN survey, Walk With Me, and OmniVLN with grounded details; added concepts for UAV-VLN, map-free social navigation, and omnidirectional DSG reasoning; updated scene-graph concept and graph edges.
## [2026-05-06] Expanded SysNav, WorldMAP, and Language-Conditioned World Modeling with paper-grounded methods/results/limitations; added multi-level ObjectNav, world-model supervision, and language-conditioned open-loop navigation concepts; updated scene/topological/world-model concepts and graph edges.
## [2026-05-06] Expanded remaining placeholder papers: CanTest failure attribution, LiveVLN continuous runtime, RoboHop segment-level topological navigation, and Three-Step Nav hierarchical global-local planning; added concepts for capability attribution, continuous VLN runtime, segment-level topological maps, and trajectory-level VLN verification; updated related concepts and graph edges.
## [2026-05-07] Expanded under-detailed paper notes for Dual-Anchoring, OmniVLA, AsyncVLA, DVGT-2, SpaceDrive, and MapGPT with grounded paper details; added state-drift, vision-geometry-action, and 3D positional-encoding concepts plus graph edges.
## [2026-05-07] Expanded HAMT and MTVM memory summaries with grounded ablations/results and linked them to state-drift and variable-length episode memory concepts.
## [2026-05-07] Ingested NoMaD, MBRA, and LeLaN paper cluster from OmniVLA reannotation section; updated OmniVLA note, graph edges, concepts, and reading tracker.
## [2026-05-07] ingest | added papers/citywalker-learning-embodied-urban-navigation-web | updated: web-scale-human-trajectory-learning, urbannav, walk-me-long-horizon-social-navigation, READING_TRACKER
## [2026-05-07] expand | papers/learning-drive-anywhere-model-based-reannotation | detailed MBRA method: EKF target poses, model-based objective, collision term, reannotation flow
## [2026-05-08] ingest | added papers/diffusion-based-planning-autonomous-driving-flexible | added concept diffusion-based-driving-planning | updated tracker and graph
## [2026-05-08] metadata | updated Semantic Scholar citation_count fields for 94 paper pages | added reusable tools/update_s2_citations.py
