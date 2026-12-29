<h1 align="center">
  <strong>Awesome-World-Models-for-Healthcare</strong>
</h1>

<div align="center">

[![Awesome](https://awesome.re/badge.svg)](https://awesome.re)
[![GitHub stars](https://img.shields.io/github/stars/chengwang96/Awesome-World-Models-for-Healthcare?style=social)](https://github.com/chengwang96/Awesome-World-Models-for-Healthcare)
[![Contributions Welcome](https://img.shields.io/badge/Contributions-Welcome-brightgreen.svg)](#-contributing)
[![Catalog validation](https://github.com/chengwang96/Awesome-World-Models-for-Healthcare/actions/workflows/validate-catalog.yml/badge.svg)](https://github.com/chengwang96/Awesome-World-Models-for-Healthcare/actions/workflows/validate-catalog.yml)
[![Link health](https://github.com/chengwang96/Awesome-World-Models-for-Healthcare/actions/workflows/check-links.yml/badge.svg)](https://github.com/chengwang96/Awesome-World-Models-for-Healthcare/actions/workflows/check-links.yml)
[![Content license: CC BY 4.0](https://img.shields.io/badge/content-CC%20BY%204.0-lightgrey.svg)](LICENSE-CONTENT)
[![Code license: MIT](https://img.shields.io/badge/code-MIT-blue.svg)](LICENSE)

A curated list of papers and open-source resources on **world models for healthcare**, including **medical imaging**, **longitudinal EHR modeling**, **clinical prediction**, **counterfactual reasoning**, **treatment planning**, and **surgical simulation**.

</div>

---

<a id="-scope"></a>

## 🎯 Scope

A **world model** learns the dynamics of an environment so that an agent can predict future states, simulate interventions, and plan actions without interacting with the real system. This catalog collects papers that apply world models, or equivalent learned dynamics models, to:

- **Medical imaging and radiology**
- **Surgical simulation and robotics**
- **Clinical decision support and treatment planning**
- **Longitudinal EHR and patient trajectories**
- **Computational biology and drug discovery**
- **Epidemiology and public health**

The main list includes work that represents a medical state, learns an executable state transition, and evaluates a rollout, simulation, counterfactual, plan, or control signal. Papers that only call themselves a world model or digital twin are not included without implemented evidence. Full criteria and metadata definitions appear at the end of this document.

---

## 📌 Contents

- [Scope](#-scope)
- [Inclusion Criteria and Taxonomy](#inclusion-criteria)
- [Monthly Reports](docs/monthly-reports/)
- [Survey Papers](#-survey-papers)
- [World Model Papers](#-world-model-papers)
- [By Topic](#-by-topic)
- [Resources](#resources)
- [Special Issues / Calls](#-special-issues--calls)
- [Project Information](#project-information)

---

## 🗓️ Monthly Reports

Editorial reviews of papers added to the catalog in each month, with evidence ratings and a full additions index.

- **November 2026**: 60 additions, 12 selected · [Review](docs/monthly-reports/2026-11/monthly-review-en.pdf) · [All 60](docs/monthly-reports/2026-11/november-index.pdf)

---

## 📚 Survey Papers

- (*arXiv'26 Perspective*) **Physiological world models need an explicit model of observation**
  [[📝 Paper](https://arxiv.org/abs/2612.31082)]

- (*arXiv'26 Perspective*) **Towards a medical world model: architecture, roadmap and endgame**
  [[📝 Paper](https://arxiv.org/abs/2612.26808)]

- (*arXiv'26 Perspective*) **Digital Twins for Clinical Development: A Five-Level Framework from Prognostic Adjustment to In-Silico Trials**
  [[📝 Paper](https://arxiv.org/abs/2611.10888)]

- (*Ann Biomed Eng'26 Perspective*) **World Foundation Models and Agentic AI in Medicine: Physiological Simulation, Digital Twins, and Clinical Decision-Making**
  [[📝 Paper](https://doi.org/10.1007/s10439-026-04445-7)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42993397/)]

- (*J Imaging Inform Med'26 Perspective*) **Toward Verifiable Medical Imaging World Models: An Engineering Framework for Evaluating Simulation Fidelity, Roll-Out Stability, and Clinical Plausibility**
  [[📝 Paper](https://doi.org/10.1007/s10278-026-02413-0)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42907729/)]

- (*arXiv'26 Perspective*) **From Prediction to Action: Population Health World Model for Digital Medicine**
  [[📝 Paper](https://arxiv.org/abs/2610.24662)]

- (*arXiv'26 Perspective*) **Rethinking World Models for Biosignals**
  [[📝 Paper](https://arxiv.org/abs/2610.17510)]

- (*Cell'26 Review*) **World Models for Biomedicine**
  [[📝 Paper](https://doi.org/10.1016/j.cell.2026.08.032)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42753693/)]

- (*Cell'26 Review*) **A World Model of the Virtual Cell**
  [[📝 Paper](https://doi.org/10.1016/j.cell.2026.08.042)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42753692/)]

- (*npj Health Syst'26 Perspective*) **Structural Requirements for Intelligent Clinical Digital Twins in Feedback-Driven Care**
  [[📝 Paper](https://doi.org/10.1038/s44401-026-00143-7)]

- (*arXiv'26*) **Surgical Video Generation From Diffusion to World Models: A Survey**
  [[📝 Paper](https://arxiv.org/abs/2608.26214)]

- (*arXiv'26 Perspective*) **Physiological World Models for Human State Transitions**
  [[📝 Paper](https://arxiv.org/abs/2608.15309)]

- (*J Robot Surg'26*) **Digital Twin-Enabled Robotic Surgery: A Bibliometric and Knowledge-Mapping Analysis from Patient-Specific Simulation to Autonomy and Clinical Translation**
  [[📝 Paper](https://doi.org/10.1007/s11701-026-03739-1)]

- (*J Biomed Opt'26*) **Optical Digital Twins for Disease Prevention, Diagnosis, Therapy, and Intervention**
  [[📝 Paper](https://doi.org/10.1117/1.JBO.31.8.080601)]

- (*JAMIA Open'26*) **Validating Medical Digital Twins for Clinical Decision Support: Beyond Predictive Accuracy**
  [[📝 Paper](https://pubmed.ncbi.nlm.nih.gov/42553720/)]

- (*arXiv'26*) **Cardiovascular Digital Twins from Physics Based to Data Driven Approaches**
  [[📝 Paper](https://arxiv.org/abs/2608.02135)]

- (*Biomed Eng Lett'26*) **Digital Twin for Neurological Conditions: A Systematic Scoping Review**
  [[📝 Paper](https://doi.org/10.1007/s13534-026-00605-9)]

- (*arXiv'26*) **Medical world models in healthcare: capabilities, evidence, and trustworthy clinical translation**
  [[📝 Paper](https://arxiv.org/abs/2607.25242)]

- (*arXiv'26*) **Medical World Models: Representing Medical States, Modelling Clinical Dynamics and Guiding Intervention Policies**
  [[📝 Paper](https://arxiv.org/abs/2606.16721)]

- (*arXiv'26*) **Towards World Models in Biomedical Research**
  [[📝 Paper](https://arxiv.org/abs/2606.05925)]

- (*arXiv'26*) **From Static Risk to Dynamic Trajectories: Toward World-Model-Inspired Clinical Prediction**
  [[📝 Paper](https://arxiv.org/abs/2605.16927)]

- (*arXiv'26*) **Grounding Clinical AI Competency in Human Cognition Through the Clinical World Model and Skill-Mix Framework**
  [[📝 Paper](https://arxiv.org/abs/2604.08226)]

- (*arXiv'26*) **Toward World Models for Epidemiology**
  [[📝 Paper](https://arxiv.org/abs/2604.09519)]

- (*NeurIPS'25 Workshop*) **Beyond Generative AI: World Models for Clinical Prediction, Counterfactuals, and Planning**
  [[📝 Paper](https://arxiv.org/abs/2511.16333)]

---

## 📝 World Model Papers

> Entries are sorted by year in descending order. See [Scope](#-scope) for inclusion criteria.

### 2027

- (*ICLR'27*) **MedRoAM: Improving Rollout Robustness and Intervention Sensitivity in Medical Language World Models**
  [[📝 Paper](https://arxiv.org/abs/2612.34548)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Refines Qwen3-based medical language world models with privileged self-distillation on cached autoregressive histories and pharmacological intervention-response alignment, recursively feeding predicted clinical values into subsequent intervention-conditioned states. Across 4B/8B/14B models it improves full-rollout Stat F1 over continued EHRWorld training by 3.54 points in-distribution and 4.49 points on eICU-CRD Demo, with 14 supervised and seven held-out response probes; recorded interventions and query times remain supplied, probe consistency is not a causal treatment effect, and no code is linked.</p>
  </details>

### 2026

- (*arXiv'26*) **Molecular Dynamics with Universal Hamiltonian Flow Maps Across Chemical Space**
  [[📝 Paper](https://arxiv.org/abs/2612.45361)]
  **Metadata:** `State: Molecule` · `Dynamics: Temporal + Mechanistic` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a universal Hamiltonian flow map that advances atomic positions and momenta at continuous timesteps up to 25 fs, trained on 3.86 million static quantum-mechanical structures by force matching and temporal self-consistency rather than reference trajectories. Across 40 organic molecules, one 25 fs step replaces 50 conventional steps while deviations in conformational populations and transition statistics remain smaller than those between two conventional MLFFs, and the same model simulates capped-Ala15 helix formation and FKBP12–DMSO dissociation without system-specific fine-tuning; explicit long-range interactions and energy-conservation and symplecticity guarantees remain open, and code and weights are only promised.</p>
  </details>

- (*arXiv'26*) **State of Mind: Learning and Evaluating World Models of Naturalistic Brain Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2611.28508)] [[💻 Code](https://github.com/yuxiangwei0808/State-of-Mind)] [[🌐 Weights](https://huggingface.co/stanjsx/Spectator)] [[🌐 Project](https://yuxiangwei0808.github.io/State-of-Mind/)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code + Weights + Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Spectator encodes 7.5-second and three-minute fMRI histories into fast and slow latent states and learns a linear stimulus-conditioned residual transition, supporting 60-second open-loop rollouts and observation-driven updating. On Algonauts 2025 it reaches fMRI correlation 0.349 and State/Forecast/Updating scores of 5.5%/16.0%/20.3%, transfers to unseen HCP 7T individuals without calibration, and remains stable over five-minute rollouts; the absolute State score remains low, evaluation uses naturalistic-viewing fMRI and frozen linear probes, and no clinical intervention is tested.</p>
  </details>

- (*Nat Comput Sci'26*) **Using multi-agent reinforcement learning to infer virtual cell models representing cell dynamics and interactions with CellTRIP**
  [[📝 Paper](https://doi.org/10.1038/s43588-026-01102-w)] [[💻 Code](https://github.com/daifengwanglab/CellTRIP)] [[🌐 Weights](https://doi.org/10.5281/zenodo.23878893)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Spatial/view + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code + Weights`
  <details>
  <summary>Why it qualifies</summary>
  <p>Models each cell as an agent with position and velocity in a learned environment, using a self-attention PPO policy to update actions and reward-shaped transitions to reconstruct target modalities and support gene- and cell-level perturbations. It evaluates simulated developmental trajectories, mouse-cortex spatial imputation, cancer-cell drug-response changes and Drosophila spatiotemporal development, with code and pretrained models released; simulation time is a learned coordinate rather than measured physical time, lineage is inferred from sparse snapshots, and gene prioritization remains computational without prospective wet-lab validation.</p>
  </details>

- (*bioRxiv'26*) **Devo: A spatiotemporal world model of cell state across development and disease**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.12.13.773672v1)] [[💻 Code](https://github.com/siyuh/Devo)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Spatial/view + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns conditional flow-matching transitions between optimally transported single-cell snapshots under developmental time, perturbation and spatial-neighborhood conditions, then feeds each generated population back for long-horizon rollouts. Trained on 1.76 million embryonic cells, it preserves most one-step accuracy through 18 transitions and evaluates held-out stages, untested morphogen combinations, knockout-stage pairs and disease progression; each biological system is fitted separately, optimal-transport pairings do not observe true same-cell trajectories, sister fates remain unresolved, and intervention predictions lack prospective wet-lab validation.</p>
  </details>

- (*arXiv'26*) **MR-World: An Evidence Dynamics World Model for Active Multi-Task MRI Understanding**
  [[📝 Paper](https://arxiv.org/abs/2612.19482)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Encodes acquired MRI contrast subsets into a four-token Belief state and learns an action-conditioned residual transformer with shared-subset targets and chained imagined intermediates to predict evidence after another contrast; realized acquisitions re-ground the state and task values guide finite-horizon selection. On BraTS-GLI and external BraTS-MEN its policies achieve budget-average Dice of 0.892/0.681, and on MR-RATE one-step dynamics reduces weighted-BCE regret by 17.6% under a common readout; evaluation is retrospective, external MEN uses one fit, scan-time savings and report factuality are not prospectively established, and source code is only promised.</p>
  </details>

- (*arXiv'26*) **DCC-WM: Demasking Causal Construction for Image-Guided Action Planning in Medical Robotics**
  [[📝 Paper](https://arxiv.org/abs/2612.38998)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Spatial/view + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Uses a frozen action-conditioned visual–proprioceptive world model for paired preparation-and-execution rollouts and closed-loop replanning. On a single-patient SonoGym ultrasound-navigation task it completes 71/96 episodes (73.96%), while offline physical-phantom GLT tests assess action-target prediction; the ultrasound benchmark uses one CT-derived anatomy, explicit preparation adds only four and three successes on the generic PushT H1/H2 tasks over preparation-free control, and physical closed-loop ultrasound navigation and multi-anatomy validation remain untested.</p>
  </details>

- (*arXiv'26*) **GP-JEPA: Learning Distributional World Models under Partial Observability with Gaussian Processes**
  [[📝 Paper](https://arxiv.org/abs/2612.36031)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a shared deep-GP encoder and probabilistic latent transition from causally filtered minute-level physiology to predict a distribution over a future 20-minute window. On development-validation partitions of RAPID and VitalDB, latent error falls 9.3% and 7.0% below within-space persistence and heart-rate MSE improves 9.9% and 24.2% over the neural-stack control; other channels are mixed, the model has no multistep or intervention rollout, reserved cases are unevaluated, and no public code is released.</p>
  </details>

- (*arXiv'26*) **MedDriftWM: One-Step Medical World Models via Multi-Positive Drifting for Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2612.33778)]
  **Metadata:** `State: Medical image` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns an action-conditioned 3D latent residual generator whose drifting objective borrows same-treatment responses from similar patient histories, producing a follow-up scan in one forward pass and supporting self-forced multi-visit rollouts for treatment scoring. On HCC-TACE-Seg and MU-Glioma-Post it slightly improves tumor MAE over persistence and remains ahead through five visits, while a semi-synthetic benchmark gives the lowest tested planning regret (0.0531) and 58% optimal-action selection; real-data margins are small, the cohorts and regimen sets are limited, observational exchangeability is untestable, and no code is linked.</p>
  </details>

- (*arXiv'26*) **HistoDelta: Forecasting Serial Histology by Learning Only What Changes**
  [[📝 Paper](https://arxiv.org/abs/2612.31846)] [[🌐 Project](https://vanlinlin.github.io/HistoDelta/)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view` · `Capability: Forecast` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a depth-conditioned transformer residual on frozen CONCH tokens to forecast the next serial histology section, with 3D prostate-volume pretraining before skin-section fine-tuning. With four skin training patients per draw it reaches a mean test skill score of 0.228 against copy, and it beats copy on six held-out prostate biopsies at 100–300 µm; it predicts patch features rather than images, most skin series contain only two sections, the direct transformer wins with all training patients, clinical utility and change-map localization remain unvalidated, and the project page says code is coming soon.</p>
  </details>

- (*medRxiv'26*) **HealthFound: a health world model for quantitative reasoning on longitudinal health profiles**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.10.03.26364142v3.full)]
  **Metadata:** `State: Patient` · `Dynamics: Event sequence` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A Qwen3-32B medical language model is trained on 12.4 million constructed examples, including roughly 14-year longitudinal records from 501,936 UK Biobank participants, to score 1,074 incident endpoints and to generate future disease-event trajectories with estimated occurrence times. On 10,000 held-out participants with 77,564 post-cutoff events over up to 17 years, event recovery recall is 26.1% versus 13.3% for Delphi-2M, and zero-shot transfer to MIMIC-IV and NHANES improves over 417 endpoints; generated trajectories are evaluated by event recall rather than calibrated timing, the model is text-only, and the code repository is only promised.</p>
  </details>

- (*arXiv'26*) **Continual World Models with Historical Distribution Regularization**
  [[📝 Paper](https://arxiv.org/abs/2612.11736)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A shared neural state-space world model generates observations, evolves latent patient states, and predicts outcomes, with continual parameter integration keeping a distribution over global parameters so later MIMIC-IV batches can be absorbed without the original records. Across five seeds it raises final mortality AUROC from 0.5704 under sequential fine-tuning to 0.5898 and improves schema-shifting completion RMSE from 0.8774 to 0.8488, while separating retention from backward transfer at each checkpoint; gains are task-dependent, clinical forecasting does not improve over fine-tuning, some historical state probes worsen, and no code is linked.</p>
  </details>

- (*arXiv'26*) **SuperDose: Sample-Efficient Treatment Learning Inside a Neural World Model for Mechanistic Physiological Models**
  [[📝 Paper](https://arxiv.org/abs/2612.27897)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Fits a neural world model to one-control-step transitions of a mechanistic physiological simulator, then trains a dosing policy by backpropagating the treatment objective through 32-step learned-model rollouts. On a potassium-homeostasis model and the UVA/Padova type 1 diabetes simulator it matches direct training through the simulator with up to 8.9-fold fewer simulations, keeps glucose in range 83.5% of the time versus 77.5% for a tuned PID controller, and reproduces published experiments within 0.04 mmol/L; rollouts diverge for some held-out virtual adults, reliability depends on training coverage of states and interventions, and the authors state the results do not establish clinical performance.</p>
  </details>

- (*arXiv'26*) **When Can Patient Models Support Virtual Control Arms? A World Model and a Clinical Language Model on 72 Oncology Trials**
  [[📝 Paper](https://arxiv.org/abs/2612.22219)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns monthly patient-state transitions over laboratory values, progression, and death, rolls out virtual control trajectories, and corrects their risk level with a small real control arm. Across 72 Project Data Sphere oncology trials (43,793 patients), fully virtual controls achieve a median PFS hazard-ratio bias of 0.098 versus 0.327 for gradient boosting, and adding 10% real controls narrows 95% intervals by 26% with 100% coverage; there is no untouched test set, randomized trials with real hazard ratios are few, and the authors note the numbers are somewhat optimistic.</p>
  </details>

- (*arXiv'26*) **Simulating Patient Trajectories at Health-System Scale with a Generative EHR Foundation Model**
  [[📝 Paper](https://arxiv.org/abs/2612.19656)] [[💻 Code](https://github.com/ipolharvard/ethos-ares)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>A generative EHR foundation model learns to continue time-ordered care after a patient history, and risks are read as the share of resolved simulated trajectories containing each outcome. Pretrained on more than six million Mass General Brigham patients and evaluated without task-specific fine-tuning, it matches or beats 43 task-specific MEDS-TAB models on 40 returning-patient tasks and all 43 tasks in held-out and community-hospital cohorts, with 1-year office-visit AUC 0.786 versus 0.687; long-horizon absolute risks are overestimated, weights cannot be released, and paired comparison with Epic scores is precluded by differing cohorts.</p>
  </details>

- (*arXiv'26*) **LQ-Molecule: Modeling all-atom biomolecular dynamics**
  [[📝 Paper](https://arxiv.org/abs/2612.11317)] [[💻 Code](https://github.com/LingQiong-AI-Lab/LQ-Molecule)] [[🌐 Weights](https://huggingface.co/LingQiongAILab/LQ-Molecule)]
  **Metadata:** `State: Molecule` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code + Weights`
  <details>
  <summary>Why it qualifies</summary>
  <p>A non-Markovian all-atom generative model couples a dual-track spatiotemporal diffusion trunk to continuous physical-time clocks and a multiscale memory, so it can roll a structure forward across hundreds of nanoseconds and also generate transition pathways, reconstruct sparse trajectories, and retrodict earlier states. Across five matched benchmarks of 262 systems it matches or edges specialist monomer baselines on conformational distributions, temporal correlations, and local geometry, with over 100-fold acceleration versus explicit-solvent enhanced sampling; monomer gains are modest with confidence intervals spanning zero, the held-out transition test has only six complexes and does not separate temporal ordering from a shuffled control, and released weights carry an academic non-commercial license.</p>
  </details>

- (*arXiv'26*) **ProtWorld: An Action-Conditioned World Model of Protein Molecular Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2612.18259)]
  **Metadata:** `State: Molecule` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A label-free action lens maps protein conformations to discrete metastable codes, hindsight frame labels train an action policy, and an action- and lag-conditioned flow-matching generator predicts the structure at a specified physical time. Selecting a target code steers tetrapeptides to rare states in 47.3% of single calls versus 31.2% for tuned guidance, and policy-driven rollouts reproduce 500 ns mdCATH trajectories within five calls, beating MarS-FM on secondary structure and state populations; experiments stay at 350–450 K, reach only 4% distance-calibrated success on some domains, do not test microsecond folding or binding, and no code is linked.</p>
  </details>

- (*NeurIPS'26*) **Competing Event World Models: Autoregressive Generation Under Interventions on When and What to Do**
  [[📝 Paper](https://arxiv.org/abs/2612.04199)] [[🌐 Project](https://github.com/rajesh-lab/competing-event-models)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Models each event type with its own latent-time distribution, so the earliest sampled event advances an irregular clinical trajectory and a policy can intervene on both what is done and when. On a cancer tumor-volume simulator it recovers sequential-treatment effects under a shifted policy with NRMSE 0.184 versus 0.327 for ERM, and on 246,773 MIMIC-IV trajectories it leads three of four risk tasks; real-data evaluation is predictive rather than causal, and effect recovery is demonstrated only in simulation under stated identifiability assumptions.</p>
  </details>

- (*arXiv'26*) **Simulating the Patient, Not Just the Population: Aligning Autoregressive Patient Simulators for Clinical Faithfulness**
  [[📝 Paper](https://arxiv.org/abs/2612.09457)] [[💻 Code](https://github.com/jameszhou-gl/CLiPS)]
  **Metadata:** `State: Patient` · `Dynamics: Event sequence` · `Capability: Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>An autoregressive patient simulator generates longitudinal diagnosis, procedure, medication, laboratory, and mortality sequences from a clinical-text prefix, with knowledge-guided fine-tuning and demographic-constrained decoding to keep each generated trajectory patient-coherent. On 322,103 MIMIC-IV admissions it improves context grounding, diagnosis–treatment coherence, and demographic validity while preserving distributional realism and privacy risk; evaluation is single-source, faithfulness is judged against bounded rules and blinded review, and generated trajectories are not validated treatment counterfactuals.</p>
  </details>

- (*arXiv'26*) **HiSAR: Hierarchical Patient State-Action Representations for Efficient EHR World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2612.09456)] [[💻 Code](https://github.com/jameszhou-gl/HiSAR)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Encodes native ICU variables into hierarchical patient-state and clinical-action latents, then uses an action-conditioned causal Transformer to predict the next latent state; on 72,208 MIMIC-IV ICU stays it supports 24-hour recursive forecasting of 124 clinical variables and improves latent trajectory separation between stable and deteriorating patients, but evaluation is single-source and retrospective, and treatment effects are not causally identified.</p>
  </details>

- (*arXiv'26*) **A Physics-Grounded World Model of Brain Tissue: Rendering, Inverting and Intervening on Microstructure in MRI**
  [[📝 Paper](https://arxiv.org/abs/2612.02861)]
  **Metadata:** `State: Anatomy` · `Dynamics: Mechanistic` · `Capability: Simulate + Counterfactual + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A differentiable neural-operator renderer trained on 100K simulated microstructures at 0.2 µm maps tissue states of iron, myelin, and free water to multi-echo GRE magnitude and susceptibility with fiber-orientation dependence; inverse rendering recovers those maps and an intervention through a label-free disease stage produces model-based healthy twins. It matches cohort-measured white-matter orientation dependence across 1,379 scans, agrees with histology in an ex vivo MS brain, beats tissue-space, image-to-image, and flow-matching twins on synthetic pairs, and ranks in vivo echo schedules with ρ=0.92; the model has no temporal dynamics, individual twins are validated only in simulation, code and weights are only promised, and regional parameter leakage limits quantitative interpretation.</p>
  </details>

- (*arXiv'26*) **ETHOS-flex: Autoregressive Generation of Irregular, Mixed-Type Clinical Event Sequences**
  [[📝 Paper](https://arxiv.org/abs/2612.05255)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Fuses each EHR event's code, continuous inter-event time, and continuous measurement into one sequence position, then learns conditional distributions for all three and autoregressively samples future patient trajectories. On 299,712 MIMIC-IV patients it improves zero-shot outcome prediction and four laboratory forecasting tasks over ETHOS at roughly two-fifths the inference cost, with 100 sampled trajectories per outcome; evaluation is single-hospital and acute-stay, and treatment-conditioned state changes are not modeled.</p>
  </details>

- (*arXiv'26*) **VoxLQ: Longitudinal Brain MRI Interpolation with Actual Follow-Up Intervals and Native 3D Quadratic Deformation**
  [[📝 Paper](https://arxiv.org/abs/2612.02957)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal + Spatial/view` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Models a subject's brain anatomy as a continuous 3D deformation trajectory: four observed MRI scans with their actual follow-up intervals produce a quadratic deformation prior, and a temporally conditioned 3D network refines it to synthesize a missing visit. On a subject-disjoint ADNI test set it reduces masked MSE by 10.69% and improves PSNR by 0.46 dB over the strongest pairwise baseline; evaluation is limited to interval interpolation on one cohort, and extrapolation outside the observed window can amplify deformation error.</p>
  </details>

- (*arXiv'26*) **VESALIUS: A Generalist World Model of Human Anatomy from Sparse Medical Observations**
  [[📝 Paper](https://arxiv.org/abs/2612.04833)] [[🌐 Project](https://vesalius.pai-healthcare.com)]
  **Metadata:** `State: Anatomy` · `Dynamics: Spatial/view + Temporal` · `Capability: Forecast + Simulate` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Encodes 1–24 spatially located slices with their acquisition geometry into patient-specific anatomical-state tokens, then decodes arbitrary held-out planes, segmentations, per-pixel uncertainty, and time-indexed frames within cine sequences. Pretrained on 918,998 single-acquisition records and 60,302 multi-examination sets across 547 datasets, it wins all 118 sparse-input comparisons, estimates left-ventricular ejection fraction within 2.47 points from three cine views, and guides two extra slices that cut volume error by up to 56%; the selection study is retrospective, pathology validation uses an automated detector rather than readers, and cross-examination progression rollout remains proposed rather than evaluated.</p>
  </details>

- (*arXiv'26*) **GeXCo: Geometry-Aware World Model Conditioning for Biplanar X-ray-to-CT Reconstruction**
  [[📝 Paper](https://arxiv.org/abs/2612.05724)] [[💻 Code](https://github.com/danielemolino/GeXCo)]
  **Metadata:** `State: Anatomy` · `Dynamics: Spatial/view` · `Capability: Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>A self-supervised JEPA world model learns to predict the same patient's thoracic representation under a different radiographic viewing angle, and its geometry-aware features condition a rectified-flow denoiser that reconstructs a 3D CT volume from two orthogonal chest views. On CT-RATE it improves Fréchet Radiomic Distance by 16%, anatomical Dice by 12.5%, and mAP by 8% while remaining within 0.5 dB volumetric PSNR of the best competitor, with consistent gains on the LIDC-IDRI and RadChestCT CT-derived benchmarks; training and evaluation use synthetic DRRs or CT-derived projections rather than acquired radiographs, focal lesions are often below projection contrast, and reconstructed pathology is not clinically validated.</p>
  </details>

- (*Medical Image Analysis'26*) **QCC-WM: Linking Macro-State Dynamics and Visual Generation via Quotient Causal Construction**
  [[📝 Paper](https://arxiv.org/abs/2611.12353)] [[📝 DOI](https://doi.org/10.1016/j.media.2026.104391)]
  **Metadata:** `State: Medical image` · `Dynamics: Temporal + Spatial/view + Action-conditioned` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An action-guided quotient mapping aggregates local ultrasound features into macro-nodes with spatial support, then recursively predicts node content and motion under 6-DoF probe translation and rotation, using the predicted motion to transport historical appearance into generated future frames. On US-VLA it reduces four-step ROI-MSE to 0.01861 and lowers LPIPS by 48.59%, 41.68%, and 30.23% at four, eight, and sixteen steps, with additional Freehand-US runs; evaluation is video-forecast fidelity rather than downstream probe control, and no code is linked.</p>
  </details>

- (*arXiv'26*) **CoRe-WM: Conditioned Response-State World Modeling for Longitudinal Treatment-Response Prediction in Breast DCE-MRI**
  [[📝 Paper](https://arxiv.org/abs/2610.25333)]
  **Metadata:** `State: Medical image` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A conditioned latent transition model advances the next DCE-MRI state from the observed visit sequence, with the assigned regimen and clinical profile entering through additive shift and feature-wise modulation, and a factorized response pathway tracking lesion morphology. On 808 I-SPY2 patients it reaches pCR AUROC 0.7337, 0.7545, and 0.7620 at T0, T0–T1, and T0–T2, and transfers to 156 I-SPY1 patients; the frozen readout predicts response rather than comparing regimens, external validation is one cohort, and code is promised only after publication.</p>
  </details>

- (*Findings of EMNLP'26*) **MedACE: A Time-Aware Asynchronous Clinical Environment for Long-Horizon Medical Treatment Decision-Making**
  [[📝 Paper](https://aclanthology.org/2026.findings-emnlp.2316/)] [[📝 DOI](https://doi.org/10.18653/2026.findings-emnlp.2316)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A dual-branch JEPA-style clinical world model learns future latent patient states conditioned on timestamped history, elapsed time, treatment actions, and textual disease context, then decodes latent states into observable clinical feedback. In MIMIC-IV hospital and ICU scenarios it supports physiological forecasting, clinical-consistency checks, and closed-loop physician-agent interaction; evaluation is retrospective and single-source, and preliminary outcome-reward RL showed instability including higher failure/death rates, so it is not validated as a safe treatment policy.</p>
  </details>

- (*arXiv'26*) **Poetics: A Unified Training Framework for Generative Patient Models**
  [[📝 Paper](https://arxiv.org/abs/2612.01795)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A Qwen3-14B-based autoregressive patient model is trained across state completion, future prediction, and evidence updating, then aligned to emit joint multi-scenario laboratory panels and optimized with GRPO against proper scoring rules. On held-out UK Biobank participants it reaches 365-day macro AUROC 0.8315 versus 0.8156 for histogram gradient boosting, and on 512 external MIMIC-IV patients it reduces same-visit panel-completion CRPS by 0.0570; 90% interval coverage is only 43.78%, treatment-conditioned transitions remain a proposed extension, and no code is released.</p>
  </details>

- (*arXiv'26*) **PedsFM: Learning Pediatric Trajectories at Native Physiological Resolution with a Hybrid Discrete-Continuous Architecture**
  [[📝 Paper](https://arxiv.org/abs/2611.40221)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A decoder-only generative model jointly represents discrete clinical events and continuous physiological values through separate embeddings and dual prediction heads, learning transitions from a 65,228-hospitalization PICU training corpus across three U.S. hospitals. Ten-sample autoregressive rollouts from the first 12 hours reproduce the next 12 hours of vital signs better than carry-forward for most variables on a 7,682-hospitalization held-out set, and medication conditioning shows coherent shifts for two drug–vital pairs; evaluation covers only these three hospitals, the authors provide no public data or code link, and treatment effects are not causally identified.</p>
  </details>

- (*arXiv'26*) **From Actions to Reactions: Learning Instrument-Conditioned Tissue Geometry for Surgical World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2611.39936)] [[🌐 Project](https://GenerativeIntelligence-HITSZ.github.io/SurgReact/)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>SurgReact forecasts future instrument keypoints and pointmaps from visual history and planned robot actions, then learns an instrument-conditioned tissue-reaction field that refines future scene coordinates before guiding video synthesis. Across 29 Open-H phantom and ex vivo subsets it improves geometry and interaction fidelity over six surgical world-model baselines, supports four-chunk autoregressive rollouts to 21.33 s, and generated data improve downstream policy success; evaluation is limited to phantom and ex vivo recordings without patient outcomes or closed-loop clinical deployment.</p>
  </details>

- (*arXiv'26*) **ColonoWorld: Camera-Controlled Full-Procedure Colonoscopy Video Generation**
  [[📝 Paper](https://arxiv.org/abs/2611.30372)] [[💻 Code](https://github.com/AIDASLab/ColonoWorld)] [[🌐 Project](https://aidaslab.github.io/ColonoWorld/)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate` · `Assets: Code + Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>A Cosmos-based video world model conditions each generated frame on a commanded fisheye camera trajectory and a rendered 3D colon tube, chaining 189-frame chunks into a cecum-to-rectum procedure while placing polyps, instruments, snares, irrigation, and narrow-band imaging at specified times. On 22 held-out REAL-Colon clips it reduces camera-trajectory error by 32% and FVD by 29%, and six synthetic colon shapes test unseen full-procedure generation; the tube is a coarse anatomical proxy, evaluation uses trajectories recovered from retrospective videos, and no autonomous navigation or patient safety outcome is tested.</p>
  </details>

- (*arXiv'26*) **SonoAtlasWorld: Anatomy-Grounded Ultrasound World Models for Wide-Range Scanning**
  [[📝 Paper](https://arxiv.org/abs/2611.26867)] [[🌐 Project](https://sonoatlasworld.github.io/SonoAtlasWorld/)]
  **Metadata:** `State: Anatomy` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Simulate` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>A persistent CT-derived 3D anatomical asset serves as the scan state, with probe actions selecting cross-sections and acoustic visibility for a causal conditional video generator trained on clinical ultrasound. On 40 held-out volumes it improves anatomy-following indices over action- and geometry-conditioned baselines, sustains repeated 40-cycle rollouts with 3.46× less brightness drift, and its generated demonstrations raise simulated key-plane acquisition success on unseen anatomies from 48.2% to 81.2%; static assets omit probe-induced deformation, and policy validation remains in simulation without physical-robot transfer.</p>
  </details>

- (*arXiv'26*) **PhysCARD: Physics-Grounded Reaction-Diffusion Learning for Long-Horizon Electrophysiology Simulation in Cardiac Digital Twins**
  [[📝 Paper](https://arxiv.org/abs/2611.39819)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Mechanistic` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An operator-split graph surrogate learns a rest-anchored cellular excitation-recovery operator and a physics-encoded diffusion operator, then composes them autoregressively to simulate trans-membrane potential across patient-specific biventricular meshes. On MRI-derived post-infarction meshes it reduces long-horizon rollout RMSE to 4.52 mV with 1.23/3.71 ms activation and repolarization errors, and generalizes to an unseen mesh above one million nodes at up to 168× openCARP speedup; ground truth and pacing experiments remain simulation-based, with no prospective patient or arrhythmia-treatment validation.</p>
  </details>

- (*arXiv'26*) **SurgGenesis: A Generative Surgical World Model for Future-Aware Surgical Understanding**
  [[📝 Paper](https://arxiv.org/abs/2611.32054)] [[💻 Code](https://github.com/Zh-Qr/SurgGenesis)] [[🌐 Project](https://zh-qr.github.io/SurgGenesis/)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code + Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>A WAN2.2 video diffusion model is progressively adapted to surgical domains and conditions latent future states on observed endoscopic context plus a structured procedure-phase and instrument–verb–target prompt. On Cholec80/T50/Track20 it lowers the prediction gap to real futures and improves 1–5 s frame RMSE and FVD, while generated long-tail clips improve segmentation, triplet recognition, and 3D reconstruction; the action condition is textual rather than kinematic, evaluation is retrospective on public laparoscopic datasets, and downstream gains do not establish clinical utility.</p>
  </details>

- (*bioRxiv'26*) **Forecasting Human Sleep Dynamics with a Latent-State Framework**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.23.768504v1)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An EEG epoch encoder and Transformer sequence predictor map 30 minutes of EEG tokens to a two-dimensional latent sleep state and forecast the next 10 minutes in one parallel pass. Across 5,419 SHHS participants it reaches 72.11% four-class accuracy overall and 90.71% in the lowest predicted-risk decile, transfers without training to 943 PhysioNet participants at 70.32%, and uses feature perturbations to rank candidate intervention windows; evaluation is retrospective, perturbation sensitivity is model-based rather than a causal intervention effect, and no prospective stimulation trial is reported.</p>
  </details>

- (*arXiv'26*) **Beyond Pose Control: Anatomically Consistent Ultrasound Video Generation**
  [[📝 Paper](https://arxiv.org/abs/2611.34622)]
  **Metadata:** `State: Anatomy` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Given a first ultrasound frame and a probe trajectory, a video diffusion transformer generates successive B-mode chunks while a population anatomy prior fills unscanned regions and a 3D latent memory reslices previously observed anatomy. Thyroid, kidney, and lumbar-spine experiments improve fidelity, pose following, revisit consistency, and expert rating; the evaluation is generative and observational, so closed-loop probe-navigation planning and clinical outcomes remain untested.</p>
  </details>

- (*arXiv'26*) **TWICE: Toward a digital twin of ICU patients with a generative event model for forecasting trajectories and simulating treatment response**
  [[📝 Paper](https://arxiv.org/abs/2611.27028)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A 79M-parameter decoder-only transformer continues tokenized ICU event streams, sampling 50 future records per patient to read 19 outcomes without task-specific training and to simulate writing treatments into the record. On held-out patients it matches the best of 144 supervised configurations (mean AUROC 0.836 vs. 0.834) and reproduces known drug side effects, but it comes from one health system, medications are orders rather than administrations, and opposite treatments moved target forecasts like the correct treatment; simulated treatment effects are not yet valid causal estimates.</p>
  </details>

- (*IEEE TBME'26*) **InterGenEHR+: An Interactive Framework for Natural Language-Conditioned Generation of Longitudinal Patient Trajectories**
  [[📝 Paper](https://arxiv.org/abs/2611.33788)] [[🌐 Project](https://panxulab.github.io/InterGenEHR/)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Simulate` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Conditional VAE and diffusion backbones fill masked cells in single-time or 96-step VV-ECMO EHR trajectories, with an optional LLM parser converting clinician scenarios into constraints. Across 874 Duke–Emory patients, synthetic trajectories preserve distributional fidelity, imputation accuracy, clinician-rated plausibility, and mortality-model utility; the models learn observational associations, are not counterfactual treatment simulators, can produce internally inconsistent records, and have not been tested on an external hospital.</p>
  </details>

- (*arXiv'26*) **KineState-SWAM: A Surgical World Action Model with Explicit Kinematics and Causal Interaction Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2611.28871)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A flow-matching policy predicts joint trajectories from a persistent interaction state, robot configuration, and task instruction; URDF kinematics convert them into surface-motion tokens, while recurrent geometry-guided state transport and a state-geometry adapter generate future surgical video. On 5,255 dVRK cholecystectomy clips spanning 17 tasks, it improves action accuracy and video fidelity over matched baselines, with long-horizon ablations supporting state carry; evaluation remains open-loop on held-out clips and does not include closed-loop robot-policy or patient-outcome validation.</p>
  </details>

- (*arXiv'26*) **A world model for longitudinal health-trajectory prediction in older adults across multinational cohorts**
  [[📝 Paper](https://arxiv.org/abs/2611.28175)] [[💻 Code](https://github.com/wujingyipku/Health-World-Model)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>A JEPA state encoder and action- and context-conditioned latent predictor roll health states forward under specified lifestyle and medication regimes, with heads for mortality and ADL/IADL worsening. The model is trained on HRS and evaluated without refitting in ELSA and CHARLS across five horizons, and action-regime rollouts preserve clinically expected risk ordering; the action effects are learned from observational cohorts, two-year survey intervals limit temporal resolution, open-loop rollout can accumulate error, and causal or prospective clinical benefit is not established.</p>
  </details>

- (*arXiv'26*) **ReliFlow: Reliability-Calibrated Residual Transport for Combinatorial Single-Cell Perturbation Prediction**
  [[📝 Paper](https://arxiv.org/abs/2611.23999)]
  **Metadata:** `State: Cell` · `Dynamics: Action-conditioned` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A conditional flow-matching model transports control-cell populations toward combined genetic or chemical perturbation states, using training-only reliability estimates to calibrate an additive source and a learned residual field for non-additive interactions. Condition-disjoint Norman and ComboSciPlex splits evaluate transcriptomic distributions for unseen perturbation combinations and improve response MAE over scDFM; this is a one-step intervention-conditioned state distribution rather than a time-resolved lineage or sequential-treatment rollout, and the evidence is computational without wet-lab validation.</p>
  </details>

- (*arXiv'26*) **Feature-Space Latent Forecasting for Endoscopic Surgical Video Understanding**
  [[📝 Paper](https://arxiv.org/abs/2611.18750)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A masked transformer predicts future multi-layer vision-foundation-model feature tokens for endoscopic clips from observed context alone, and lightweight heads consume these forecasts for phase anticipation, tool-presence prediction, and remaining-time estimation. On the held-out Cholec80 split, forecast features improve macro-F1 and timing error over feature persistence and RGB forecasting baselines at 1–5 s phase/tool horizons and 2–5 min remaining-time horizons; only short-term laparoscopic anticipation is tested, rare instruments remain weak, and no external-hospital or clinical-outcome validation is reported.</p>
  </details>

- (*arXiv'26*) **LIFT: Latent Flow Matching for Probabilistic Cell Fate Dynamics with Single Cell Snapshots**
  [[📝 Paper](https://arxiv.org/abs/2611.25917)] [[💻 Code](https://github.com/van-genshin-wander/LIFT)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>A variational autoencoder encodes one-to-many outcomes into a latent state, a conditional prior samples from the initial cell state alone, and a Mean Flow decoder predicts the future molecular state directly. Synthetic branching and lineage-traced mouse hematopoiesis and fibroblast reprogramming evaluate population recovery and graded fate probabilities; the coupling and terminal states are observational, the method does not identify a unique intermediate trajectory, and the human evaluation is limited to publicly available lineage-tracing data.</p>
  </details>

- (*bioRxiv'26*) **Biologically Guided Deep Learning for Personalized PSA Forecasting in Intermittent Prostate Cancer Therapy**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.19.767900v1)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A physics-informed neural network combines a learned patient history representation with a Lotka-Volterra treatment response model to roll prostate-specific antigen trajectories forward under recorded intermittent androgen-deprivation schedules. Ten patients withheld from population pretraining are evaluated over recursive forecasts with patient-specific fine-tuning; the cohort is small, treatment inputs are observational, and the paper does not demonstrate learned treatment policies or causal schedule effects.</p>
  </details>

- (*arXiv'26*) **MitoWorld: A Stochastic World Model of the Single-Cell Cycle under Genetic Perturbation**
  [[📝 Paper](https://arxiv.org/abs/2611.23953)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A gene-conditioned Ornstein-Uhlenbeck transition advances a Gaussian latent cell state through stochastic rollouts, a learned hazard terminates each trajectory at division, and a diffusion renderer produces future images. On 325 held-out MitoCheck tracks spanning 17 knockdowns and a control, it evaluates long-horizon appearance, same-cell correspondence, latent uncertainty, and division timing; the screen is retrospective and single-source, and no code is linked.</p>
  </details>

- (*arXiv'26*) **Horizontal Flow Matching for Single-Cell Spatiotemporal Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2611.24764)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Spatial/view` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Jointly estimates snapshot alignment and unbalanced Wasserstein-Fisher-Rao bridges, then an equivariant transformer predicts velocity and growth to integrate tissue state continuously from a single initial snapshot. Four spatial transcriptomics time courses evaluate tissue geometry, gene expression, cell abundance, and held-out developmental stages; each series is fitted separately, shared rigid motion is quotiented out, and no intervention or clinical outcome is tested.</p>
  </details>

- (*arXiv'26*) **Elysium: Simulation-Free Unbalanced Schrödinger Bridges**
  [[📝 Paper](https://arxiv.org/abs/2611.24763)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A killed-diffusion unbalanced Schrödinger bridge learns drift, exit rate, and entry flow from snapshot pairs, producing continuous state and population trajectories. Simulated benchmarks with known ground truth and four real single-cell time courses evaluate population matching, omitted-time interpolation, and biphasic drug response; anonymous snapshots identify only net exchange under a chosen reference, so birth-death timing and parent-offspring relations are not resolved.</p>
  </details>

- (*bioRxiv'26*) **Counterfactual aging in individual digital twin brains uncovers a latent dimension of resilience to aging**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.18.767485v1)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast + Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A connectome-constrained variational recurrent network advances 52 regional latent states through multitask fMRI, learns condition effects on BOLD, and regenerates unseen individuals. Individual-level two-fold validation on 295 Dallas Lifespan Brain Study adults supports signal and aging-marker reproduction, future cognition, and simulated aging and BMI counterfactuals; the cohort is healthy and observational, intervention responses are model-generated, and code will be released only after formal publication.</p>
  </details>

- (*arXiv'26*) **OICycle: Observe, Infer, and Intervene Cycle for Belief-State Learning in Longitudinal Clinical Decision Making**
  [[📝 Paper](https://arxiv.org/abs/2611.22826)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A learned recurrent operator updates a Gaussian belief from the prior belief, new multimodal observations, and the intervention that produced them, then predicts the next intervention, time to the next episode, and next-episode mortality across 72,075 MIMIC admissions; the latent transition mixes physiological dynamics with clinician behavior, so it does not identify causal treatment effects.</p>
  </details>

- (*arXiv'26*) **NOAH: Learning the Full Patient Journey. A Longitudinal Multimodal Time-Aware Model for Representation and Forecasting**
  [[📝 Paper](https://arxiv.org/abs/2609.09140)] [[🌐 Project](https://tsusetzky.github.io/noah/)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>A variational autoregressive transformer advances multimodal patient histories through event-level rollouts and zero-shot outcome estimation, then simulates saline-versus-Ringer's counterfactuals for sepsis patients; the SMART comparison supports only the direction of the subgroup effect, with an effect roughly twice as large and mortality overpredicted, and autoregressive exposure bias remains.</p>
  </details>

- (*arXiv'26*) **Curiosity-0826-4B: Generative Medical Event Sequence Modeling Across Pediatric and Adult Populations**
  [[📝 Paper](https://arxiv.org/abs/2611.15710)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An autoregressive medical-event Transformer advances tokenized patient histories through sampled future events and time intervals, evaluating simulation-derived mortality, pediatric disease, laboratory, and encounter predictions; mortality tasks use 20–60 trajectories per patient. Evaluation is retrospective, incomplete rollouts are discarded after retries, no public code or weights are linked, and treatment effects are not causally identified.</p>
  </details>

- (*medRxiv'26*) **Prediction of Subsolid Pulmonary Nodule Evolution from Baseline CT Using Temporal Imaging Models**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.08.12.26360292v2)]
  **Metadata:** `State: Medical image` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An interval-aware model predicts future subsolid-nodule growth and a temporally conditioned generative model synthesizes future lesion morphology from baseline CT, evaluated on 24,946 longitudinal scan pairings from 426 patients; the study is retrospective and single-center, and no treatment action is modeled.</p>
  </details>

- (*arXiv'26*) **ProTEUS: A mutation-resolved world model for closed-loop protein evolution**
  [[📝 Paper](https://arxiv.org/abs/2611.13348)] [[💻 Code](https://github.com/yikunpku/ProTEUS)]
  **Metadata:** `State: Molecule` · `Dynamics: Event sequence + Action-conditioned` · `Capability: Forecast + Plan` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Represents protein variants as latent states and mutations as actions, predicts activity across higher-order variants, and uses the model in five-round active-learning simulations and two closed-loop wet-lab engineering campaigns; the transition is mutation-induced variant state, not a physical folding trajectory.</p>
  </details>

- (*arXiv'26*) **stMIND: Learning multiscale interaction dynamics from spatial-temporal transcriptomics**
  [[📝 Paper](https://arxiv.org/abs/2611.12228)] [[💻 Code](https://github.com/LongquanLi135/stMIND)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>An interacting neural SDE infers coupled expression, spatial-migration, and proliferation dynamics from unmatched spatial transcriptomic snapshots, and evaluates held-out forecasts in axolotl regeneration and zebrafish embryogenesis; the model is observational and does not test treatment or perturbation interventions.</p>
  </details>

- (*arXiv'26*) **ICare-DT: a digital twin for continuous forecasting of intensive care patients**
  [[📝 Paper](https://arxiv.org/abs/2611.09712)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A Transformer keeps a 64-dimensional latent patient state, re-reads each new ICU hour without retraining, and issues 1–48 h competing-risk forecasts for vital-sign threshold crossings, discharge, or death; eICU-CRD evaluation includes a registered MIMIC-IV transfer read, while treatment-response prediction remains a semi-synthetic benchmark and no tested action-conditioned policy is claimed.</p>
  </details>

- (*arXiv'26*) **When to Trust Simulated Patient Responses: Support-Gated World Models for Vasopressor Decision Support**
  [[📝 Paper](https://arxiv.org/abs/2611.18458)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A recurrent dynamics ensemble predicts short-horizon mean arterial pressure responses to documented norepinephrine doses, and a behavior model gates unsupported or high-disagreement simulations before an agent proposes actions; eICU-CRD evaluation holds out 14 hospitals, but action agreement and factual error do not identify treatment effects or patient benefit.</p>
  </details>

- (*bioRxiv'26*) **Virtual dynamics of spatiotemporal single-cell interactions**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.04.764438v1)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An unbalanced mean-field Schrödinger bridge learns continuous cell-state, position, and population-size trajectories from sparse spatial transcriptomic snapshots, with ligand–receptor interaction and growth terms; five datasets test unmeasured-stage generation and in silico perturbation responses. The perturbations are hypothesis-generating, not experimentally validated interventions.</p>
  </details>

- (*arXiv'26*) **Learning a patient world model for health system simulation in intensive care**
  [[📝 Paper](https://arxiv.org/abs/2611.08392)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A frozen autoregressive model advances sparse ICU state–event histories to simulator-requested times, generating admission demand, organ-support events, and discharge proposals inside a discrete-event ICU; 14-day virtual cohorts reproduce occupancy and policy responses on MIMIC-IV, but service capacities and times are calibrated assumptions and policy effects remain observational.</p>
  </details>

- (*arXiv'26*) **Personalized health coaching via coachable health age and counterfactual wearable trajectories**
  [[📝 Paper](https://arxiv.org/abs/2611.08568)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A latent second-order transition operator conditioned on steps, sleep, and exercise rolls weekly wearable physiology forward for 12 weeks, and alternative action sequences feed a constrained coaching planner; 2.2 million person-weeks support pretraining and expert review supports plan quality, but alternative trajectories are model projections, not identified behavioral effects.</p>
  </details>

- (*arXiv'26*) **SurgTransfer: Multi-Step Latent Action Modeling for Action Transfer in Surgical World Model**
  [[📝 Paper](https://arxiv.org/abs/2611.05443)] [[💻 Code](https://github.com/bhattarailab/Surgical-Vision-World-Model)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Transfers video-derived latent action sequences to an initial surgical frame and simulates subsequent scene evolution, evaluating 14-frame continuations and surgeon-rated plausibility on SurgToolLoc and PitVis; actions are prerecorded latent trajectories, not interactive robot commands.</p>
  </details>

- (*arXiv'26*) **PulmoWorld: An Asynchronous Multimodal Medical World Model for Longitudinal Pneumonia Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2610.38289)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Propagates and observation-corrects a multimodal patient belief, evaluates four-step clinical and representation forecasts on separately fitted pneumonia cohorts, and selects actions through imagined continuations; planning is tested only in known-mechanism MASS-Syn, not as a validated clinical treatment policy.</p>
  </details>

- (*arXiv'26*) **SurgCast: Action-Conditioned Future Skeletons for Controllable Surgical World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.15645)] [[🌐 Project](https://surgcast.netlify.app/)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts future instrument skeletons from current structure, robot state, and prospective actions, then injects that predicted articulated motion into surgical video generation; teacher and four-step student improve all reported quality and instrument-consistency metrics on SutureBot and SRTH-Porcine-Cholei, without closed-loop robot-policy evaluation.</p>
  </details>

- (*medRxiv'26*) **Digital Twin Workflow for Continuous Glucose Forecasting: Real-Time Data Assimilation Using Reinforcement Learning**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.10.23.26366163v1)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Extends the earlier septic-patient glucose twin with bounded first-step residual correction and recursively propagated 15-step forecasts, evaluating ten ICU patients retrospectively; the RL action adjusts a prediction, not insulin delivery or physiological treatment.</p>
  </details>

- (*arXiv'26*) **DuoPIC: Uncertainty-Aware Voxel-Level Digital Twins of Cerebral Perfusion with Transport PDEs in Acute Stroke**
  [[📝 Paper](https://arxiv.org/abs/2610.33071)] [[💻 Code](https://github.com/detinatran/duopic)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Mechanistic` · `Capability: Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Couples regional blood flow to time-evolving tracer transport with a learned closure, evaluating masked temporal blocks and patient-held-out dynamics alongside stroke lesion maps; refitting on remaining frames is not a prospective clinical forecast or validated reperfusion-treatment simulation.</p>
  </details>

- (*arXiv'26*) **Forecasting Patient Trajectories from the Electronic Health Records with Action-Conditioned World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.23862)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A state-dependent linearization propagates latent patient-state increments under recorded ICU actions, supports free-running multi-step rollouts decoded to vital signs and laboratory values, and responds to perturbed action sequences; MIMIC-IV forecasting and downstream risk tests are observational, so action sensitivity is not a causal treatment effect.</p>
  </details>

- (*arXiv'26*) **Saga: an in silico ontology for a multimodal patient world model**
  [[📝 Paper](https://arxiv.org/abs/2610.33054)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Advances shared oncology patient states by generating events and times, appending them to history and re-encoding for eight-step free rollouts, with separate paired follow-up image evaluations; treatment-conditioned outputs do not establish causal treatment effects or planning benefit.</p>
  </details>

- (*arXiv'26*) **CaMeWM: A Causal Medical World Model for Generative Tumor Evolution and Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2610.26923)]
  **Metadata:** `State: Medical image` · `Dynamics: Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Simulates a lesion-local follow-up CT state under a supported TACE regimen and ranks sampled worlds by survival utility, evaluating factual transitions and observational policy value in 79 episodes; this is a single post-treatment transition, not an evaluated sequential treatment policy or prospective benefit.</p>
  </details>

- (*Protein Sci'26*) **DreamFold: A World Model to efficiently generate protein folding pathways in the latent space**
  [[📝 Paper](https://doi.org/10.1002/pro.70794)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42813590/)] [[📝 Preprint](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1)]
  **Metadata:** `State: Molecule` · `Dynamics: Event sequence + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Evolves latent protein conformations under dihedral moves and learns folding policies through imagined rollouts, comparing decoded pathways with molecular simulations and experimental structures; trajectories do not directly yield physical kinetics or thermodynamics.</p>
  </details>

- (*arXiv'26*) **SonoWorld: Towards Interactive Pose-Controllable Ultrasound World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.19327)] [[🌐 Project](https://iclr2027anonymous.github.io/SonoWorld/)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates future ultrasound views conditioned on probe motion and tests held-out tracked thyroid-scan rollouts and candidate direction ranking; the action-grounded set is small and no physical robot closed-loop navigation is shown.</p>
  </details>

- (*bioRxiv'26*) **scMTG reconstructs single-cell temporal dynamics with Markov transition generators**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.06.04.730241v2)] [[💻 Code](https://github.com/liuq-lab/scMTG)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns composable generative transitions between sampled single-cell time points and evaluates reconstruction of withheld intermediate populations across six datasets; inferred trajectories do not establish causal gene regulation or treatment effects.</p>
  </details>

- (*medRxiv'26*) **FERMAT: An Autoregressive Clinical Foundation Model for Disease Risk and Clinical Event Prediction**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.10.11.26365210v1)]
  **Metadata:** `State: Patient` · `Dynamics: Event sequence + Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Recursively generates clinical events and inter-event times from longitudinal EHR history, evaluating next-record events and disease risk; generated trajectories underperform representation-based five-year risk prediction and are not treatment-conditioned.</p>
  </details>

- (*arXiv'26*) **PatientWM: Towards Generalizable Clinical World Models via Unified Patient States**
  [[📝 Paper](https://arxiv.org/abs/2610.17059)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Recursively advances latent patient states under recorded clinical actions and evaluates factual multistep forecasts across EHR cohorts; candidate-action ranking uses a narrow retrospective choice set and does not validate counterfactual effects or treatment benefit.</p>
  </details>

- (*arXiv'26*) **Finsler Flow Matching: Dynamics-Aware Geodesic Interpolation for Single-Snapshot Trajectory Inference**
  [[📝 Paper](https://arxiv.org/abs/2610.11318)] [[💻 Code](https://github.com/mlbelab/FinslerFlowMatching)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a continuous stochastic cell-state transition process from a directed Markov graph and integrates it to recover withheld intermediate pancreatic-cell populations; this is differentiation-trajectory inference, not a tested treatment simulator.</p>
  </details>

- (*arXiv'26*) **Sign-Constrained Intervention Effects for Domain-Generalizable ICU World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.11090)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>PhysioWorld recurrently advances ICU vital-sign states under explicit drug and ventilator events, with eight-step free-running forecasts and dose-perturbation tests across MIMIC and VitalDB cohorts; observational evaluations do not identify causal treatment effects.</p>
  </details>

- (*arXiv'26*) **Learning response-aware patient dynamics for respiratory support**
  [[📝 Paper](https://arxiv.org/abs/2609.32782)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An autoregressive latent-state model separates state-dependent baseline change from respiratory-support-associated deviation and feeds the predicted change back into state updating; two ICU cohorts show comparable overall trajectory error and more consistent gains during physiological change, but recorded support settings support association rather than causal escalation policies.</p>
  </details>

- (*arXiv'26*) **Similar Predictive Fit but Different Latent Dynamics: Characterizing Learned Dynamical Structure in Personalized Models of Brain Disorders**
  [[📝 Paper](https://arxiv.org/abs/2610.10850)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Fits subject-specific transition distributions over EEG-derived brain states and evaluates held-out next-state prediction plus epilepsy-associated transition structure; it does not test free-running disease forecasts, diagnosis, or interventions.</p>
  </details>

- (*arXiv'26*) **MD-LLM-2: A Transferable Language Model of Molecular Dynamics with Physical Conditioning and Explicit Path Probabilities**
  [[📝 Paper](https://arxiv.org/abs/2610.10879)]
  **Metadata:** `State: Molecule` · `Dynamics: Temporal` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Autoregressively generates protein-conformation trajectories from molecular history, sequence, and physical conditions, evaluating unseen-domain structure and transition kinetics against molecular-dynamics references; no drug-efficacy or clinical task is claimed.</p>
  </details>

- (*arXiv'26*) **UltraWorld: Learning Interactive Ultrasound World Models from Untracked Clinical Videos with Acoustic Sampling Map**
  [[📝 Paper](https://arxiv.org/abs/2610.09785)] [[🌐 Project](https://ultraworld-project.github.io/)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Self-distills an action-conditioned ultrasound observation model from clinical-video priors and anatomy-guided synthetic scans, then uses imagined probe-motion rollouts for local planning; closed-loop navigation is simulated, while real clinical frames support consistency tests only.</p>
  </details>

- (*arXiv'26*) **MUMINS: Metadata-conditioned Uncertainty-aware Medical Image Next-state Synthesis**
  [[📝 Paper](https://arxiv.org/abs/2609.17169)] [[💻 Code](https://github.com/aolivtous/MUMINS)] [[🌐 Project](https://aolivtous.github.io/publications/mumins.html)]
  **Metadata:** `State: Medical image` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code + Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>A single diffusion process synthesizes a follow-up scan from a baseline scan and time interval while predicting spatial uncertainty, with explicit residual modeling and dataset-specific retraining; held-out lung CT and OASIS-3 evaluations match or beat anatomy-specific models, and official code accompanies the WACV 2027 acceptance, but the task is image-state synthesis rather than treatment-response simulation.</p>
  </details>

- (*arXiv'26*) **AG-JEPA: Anatomically Guided Joint Embedding Predictive Architecture for Neurodegenerative Representation Learning**
  [[📝 Paper](https://arxiv.org/abs/2611.18097)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Adds anatomy-specific tokens to a JEPA encoder and then learns Prog-AG-JEPA, which models Alzheimer's progression as a conditioned displacement in the frozen latent space and predicts future diagnosis and regional brain-volume change on ADNI; evaluation is retrospective, and the progression head does not synthesize follow-up scans.</p>
  </details>

- (*arXiv'26*) **One Frame, Full Heartbeat: ECG-Free Cardiac Cine MRI Synthesis via Phase-Conditioned Flow Matching**
  [[📝 Paper](https://arxiv.org/abs/2610.09397)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts phase-indexed cardiac displacement fields from an end-diastolic MRI frame and warps it into an unobserved cine cycle, evaluating ventricular volume and ejection-fraction trajectories on ACDC and external M&amp;Ms data; timing uses pathology-level templates, not measured patient-specific phase.</p>
  </details>

- (*arXiv'26*) **One Frame, Full Heartbeat: ECG-Free 4D Cardiac Cine MRI Synthesis via Radial-Decomposed Flow Matching**
  [[📝 Paper](https://arxiv.org/abs/2610.09185)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Extends phase-conditioned cardiac motion synthesis to 3D volumes with a radial-contraction prior and learned residual deformation, generating a 4D cycle from one end-diastolic volume and evaluating physiological motion and downstream imaging tasks; the canonical phase is population-derived.</p>
  </details>

- (*bioRxiv'26*) **Identifiable Inverse Optimal Transport for Single-Cell State Transitions**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.10.01.756056v1)] [[💻 Code](https://github.com/XTSgreen/IOT-single-cell-paper)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns cell-state transport and a continuous-time generator whose transition matrices propagate clone and population composition into future observations, including an independent CellTag experiment; treatment-response associations are not validated intervention rollouts.</p>
  </details>

- (*arXiv'26*) **HyperNSDE: Personalized Neural SDEs for Joint Static-Longitudinal Clinical Data Generation**
  [[📝 Paper](https://arxiv.org/abs/2610.07383)] [[💻 Code](https://github.com/perrinechassat/HyperNSDE)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Simulates irregular patient trajectories through a personalized neural SDE with learned drift and diffusion, evaluated on colorectal-cancer and Parkinson's cohorts; this is baseline-conditioned synthetic trajectory generation, without observed-history updating or treatment-action effects.</p>
  </details>

- (*arXiv'26*) **APOD: Reasoning-Guided Agentic Population Ordinary Differential Equation Discovery for Pharmacological Digital Twins**
  [[📝 Paper](https://arxiv.org/abs/2610.06227)] [[💻 Code](https://gitlab.inria.fr/compo/apod)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Mechanistic + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Discovers and fits executable dose-driven ODEs for tumor and platelet states, forecasts thrombocytopenia from first-cycle data in an independent 19-patient cohort, and simulates alternative radioligand schedules; those unobserved schedule outcomes are model projections.</p>
  </details>

- (*npj Metab Health Dis'26*) **A Digital Twin for Tracking and Forecasting Glycemia with Septic Patients in ICUs**
  [[📝 Paper](https://doi.org/10.1038/s44324-026-00132-2)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42823439/)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>A time-series transformer pretrained on one patient's continuous glucose data forecasts the next 15–30 minutes from a 30-minute history; adaptation and rolling forecasts were evaluated retrospectively in ten other septic ICU patients, without insulin-conditioned simulation or treatment planning.</p>
  </details>

- (*arXiv'26*) **An Uncertainty-Guided Digital Twin Framework for Online Adaptive Proton Therapy in Head and Neck Cancer: A Feasibility Study**
  [[📝 Paper](https://arxiv.org/abs/2609.39010)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal + Spatial/view` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Reuses an already listed longitudinal deformation-transfer model to forecast treatment-day CT/contour ensembles and derive patient-specific margins; ten retrospective cases tested downstream proton-plan adaptation, which required treatment-day CT reoptimization.</p>
  </details>

- (*arXiv'26*) **Graph World Models for Constrained Epidemic Policy Planning**
  [[📝 Paper](https://arxiv.org/abs/2609.35545)] [[💻 Code](https://anonymous.4open.science/r/epimind-9706/README.md)]
  **Metadata:** `State: Population` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>EpiMind recursively advances graph-coupled regional epidemic states under joint intervention sequences and plans resource-feasible allocations; evaluation combines simulated counterfactuals with retrospective U.S. surveillance forecasts, where unexecuted policy effects remain model-relative.</p>
  </details>

- (*Findings of EMNLP'26*) **EpiWorld: Grounding LLM Policy Agents in Epidemiological World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.02744)]
  **Metadata:** `State: Population` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns an action-conditioned regional epidemic model with delay-aware encoding and graph coupling, then runs counterfactual rollouts to ground an LLM policy agent; forecast accuracy is reported on real surveillance and simulator benchmarks, while lower hospitalizations and policy ranking come from learned or independent mechanistic simulations rather than executed interventions.</p>
  </details>

- (*arXiv'26*) **An immune world model for multiscale forecasting and therapeutic hypothesis generation**
  [[📝 Paper](https://arxiv.org/abs/2609.14709)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>An action-conditioned immune-state model is frozen before confirmation and evaluated on unseen interventions, biological contexts, and perturbation combinations while integrating cellular and tissue context into patient-response forecasts; the resulting IL-36γ plus SIRPα hypothesis remains prospectively untested.</p>
  </details>

- (*arXiv'26*) **CellCanon: An Agentic Cellular World Model for Prediction, Explanation, and Observation-Driven Updating**
  [[📝 Paper](https://arxiv.org/abs/2611.05890)] [[💻 Code](https://github.com/ZhaokangLiang123/CellCanon)]
  **Metadata:** `State: Cell` · `Dynamics: Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>A state-transition neural core predicts single-cell expression responses to drug and dose actions, while a shared world state links predictions, measurements, and evidence for observation-driven revision; 339 held-out SciPlex3 conditions test drug-disjoint forecasting, but feedback experiments are simulated rather than wet-lab interventions.</p>
  </details>

- (*arXiv'26*) **Learning Continuous Patient Trajectories from Electronic Health Records**
  [[📝 Paper](https://arxiv.org/abs/2609.36144)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>EHRFlow conditions multi-marginal flow matching on encoded patient history to learn continuous-time dynamics that forecast clinical codes at arbitrary horizons; external validation exceeds autoregressive baselines, and classifier-free guidance on a treatment embedding recovers a known antihypertensive effect in paired and split-arm Synthea simulations, not in real trial data.</p>
  </details>

- (*arXiv'26*) **Intervention-Conditioned Counterfactual Human Digital Twin Generator**
  [[📝 Paper](https://arxiv.org/abs/2610.40664)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>CHDT generates complete longitudinal patient-state trajectories under alternative interventions while explicitly handling irregular visit intervals and cross-mediator dependencies; ADNI and ALPACA evaluations test long-horizon fidelity, but identification rests on stated causal assumptions and ALPACA is simulator-generated.</p>
  </details>

- (*arXiv'26*) **SurgGMF: Fully Causal Gaussian Motion Forecasting for Anticipatory Surgical Scene Rendering**
  [[📝 Paper](https://arxiv.org/abs/2609.34733)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts five future teacher-derived Gaussian geometry states from past surgical-scene motion and renders them without target-frame Gaussian attributes; evaluation spans 12 EndoNeRF/StereoMIS slices, with no action conditioning or end-to-end prospective deployment test.</p>
  </details>

- (*arXiv'26*) **Towards Surgical World-Action Modeling: A Preliminary Joint Visual-Trajectory Forecasting for Surgical Motion Planning**
  [[📝 Paper](https://arxiv.org/abs/2608.20284)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Recursively predicts 15 future surgical visual states and instrument positions in three-step chunks on SurgWMBench; evaluated forecasts degrade with horizon, and the paper does not implement action-conditioned control.</p>
  </details>

- (*arXiv'26*) **Scanning While Imagining: A Scene-Graph World Model for Robotic Ultrasound Navigation**
  [[📝 Paper](https://arxiv.org/abs/2609.32837)] [[🌐 Project](https://noseefood.github.io/us-sonograph-wm/)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Forecast + Plan + Control` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>A Transformer advances anatomical scene graphs and probe poses under candidate motions, and a receding-horizon planner rolls out imagined graphs before execution; spatial-relation F1 stays above 93% over 20 steps, with 73.7% robot-phantom success, but supervision and goal graphs come from CT label maps rather than tracked clinical ultrasound.</p>
  </details>

- (*bioRxiv'26*) **AnnFlux: Object-Conditioned Neural Stochastic Differential Equations for Single-Cell Perturbation Dynamics**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.09.01.748703v1)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Integrates an object-conditioned latent stochastic drift from control-cell states to later perturbed populations, recovering a held-out one-day EMT time point and testing unseen perturbation combinations; it does not evaluate sequential drug treatment.</p>
  </details>

- (*bioRxiv'26*) **MEGA-ODE: Learning Biologically Structured and Navigable Continuous Perturbation Dynamics from Sparse Omics**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.08.05.742921v1)] [[💻 Code](https://github.com/Candlelight-XYJ/MEGA-ODE)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Evolves transcriptomic and proteomic states through graph-constrained neural-ODE experts and evaluates held-out future-time profiles; virtual transcription-factor screens are in silico hypotheses rather than validated treatment effects.</p>
  </details>

- (*arXiv'26*) **MRFlow: Mechanism-Structured Residual Flow Matching for Virtual Cell Perturbation Prediction**
  [[📝 Paper](https://arxiv.org/abs/2610.13966)]
  **Metadata:** `State: Cell` · `Dynamics: Action-conditioned` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a conditional flow-matching field that transports control-cell populations toward perturbed states, combining shared mechanism dictionaries with condition-specific and nonlinear residual terms; eight gene and drug benchmarks test population transport, but the method predicts one perturbation response rather than sequential treatment rollouts.</p>
  </details>

- (*NeurIPS'26 Workshop*) **VCLMU: Mechanism-Centric Virtual Cell World Modeling for Perturbation Response**
  [[📝 Paper](https://arxiv.org/abs/2610.04475)]
  **Metadata:** `State: Cell` · `Dynamics: Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Represents cells as latent mechanism units and applies genetic perturbations as actions that induce mechanism-specific stochastic transitions before decoding transcriptional responses; six perturbation-disjoint downstream benchmarks test response recovery, although test perturbations may still appear in separate pretraining corpora and the model is not evaluated on sequential treatments.</p>
  </details>

- (*Cell'26*) **RegVelo: Gene-Regulatory-Informed Dynamics of Single Cells**
  [[📝 Paper](https://doi.org/10.1016/j.cell.2026.04.022)] [[💻 Code](https://github.com/theislab/regvelo)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns gene-regulatory splicing dynamics and propagates CellRank transitions to terminal cell-fate probabilities after simulated transcription-factor knockouts; selected predictions were tested with CRISPR and Perturb-seq in developmental biology, without a disease or treatment endpoint.</p>
  </details>

- (*medRxiv'26*) **A World Model Simulates the Latent Dynamics of Human Health**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.09.19.26363460v1)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>HealthFlux evolves a patient-health latent state by neural ODE between observations and revises it when measurements arrive; event-free state simulations forecast disease and mortality after one-to-five-year observation blackouts, without evaluating treatment counterfactuals.</p>
  </details>

- (*bioRxiv'26*) **PHAROS: Turning Single-Cell Perturbation Models into Target-Directed Drug-Combination Screens**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.09.08.749477v1)] [[💻 Code](https://github.com/jbezney61/PHAROS)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>PHAROS chains a pretrained drug-conditioned cell-state transition model across ordered two-drug paths and searches for paths approaching a target state; combination responses are evaluated in cell-line datasets, while patient-tumor rankings remain exploratory.</p>
  </details>

- (*bioRxiv'26*) **Forecasting Cell State Futures from Static Snapshots**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.02.08.704720v2)] [[💻 Code](https://github.com/EperLuo/CellTempo)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>CellTempo autoregressively generates multi-step transcriptomic cell states from an initial snapshot and evaluates lineage and perturbation-initiated fate trajectories; training trajectories are inferred from snapshot data, and drug effects are hypotheses rather than validated therapies.</p>
  </details>

- (*Front Med'26*) **Beyond Static Risk Scores: Dynamic World Models Simulating Patient-Specific Trajectories to Inform Preoperative Risk Mitigation Strategies**
  [[📝 Paper](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1913206/full)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>DPWM learns action-conditioned latent patient dynamics and samples prior-driven multi-step trajectories to rank short-window preoperative strategies; evaluation on MIMIC-IV, eICU-CRD and VitalDB is retrospective and does not establish causal intervention benefit.</p>
  </details>

- (*Nature'26*) **An Operational Perturbation Proteomics-Based Virtual Cell Model**
  [[📝 Paper](https://doi.org/10.1038/s41586-026-11001-9)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42717098/)] [[💻 Code](https://github.com/guomics-lab/PTV-1)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>ProteinTalks learns proteomic dynamics from baseline under a specified drug perturbation, integrates a neural ODE to predict 6/24/48-hour states, and uses those trajectories for cancer drug-efficacy and combination-synergy prediction; it does not demonstrate changing-treatment rollouts, sequential planning, or clinical benefit.</p>
  </details>

- (*ECCV'26*) **CLARITY: Medical World Model for Guiding Treatment Decisions by Modeling Context-Aware Disease Trajectories in Latent Space**
  [[📝 Paper](https://arxiv.org/abs/2512.08029)] [[💻 Code](https://github.com/DingTianxingjian/CLARITY)] [[🌐 Project](https://dingtianxingjian.github.io/clarity-project-page/)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Counterfactual + Plan` · `Assets: Code + Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Rolls latent disease states forward under alternative treatments to support clinical decisions.</p>
  </details>

- (*arXiv'26*) **NVIDIA Cosmos-H-Dreams: Real-Time Generative Physics Simulation for Surgical Robotics**
  [[📝 Paper](https://arxiv.org/abs/2608.24199)] [[💻 Code](https://github.com/isaac-for-healthcare/Cosmos-H-Dreams)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Dreams)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate` · `Assets: Code + Weights`
  <details>
  <summary>Why it qualifies</summary>
  <p>Distills a surgical video world model into a streaming simulator that advances generated observations under robot-kinematic actions and feeds them back to policies; evaluates closed-loop suturing tasks against physical dVRK experiments, with task-dependent simulation fidelity.</p>
  </details>

- (*arXiv'26*) **Progressive Experience Fusion for Multi-Task World Model Control in Endovascular Navigation**
  [[📝 Paper](https://arxiv.org/abs/2608.18647)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>PEF learns guidewire-state transitions, rewards, and values for TD-MPC2 rollouts, then selects rotation and translation commands through model-predictive planning; evaluates patient-derived vascular simulations and an unseen fluoroscopic stroke phantom, not in-patient navigation.</p>
  </details>

- (*arXiv'26*) **Surgical WAM: A World-Action Model for Data-Efficient Surgical Robot Learning**
  [[📝 Paper](https://arxiv.org/abs/2608.11204)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Jointly samples future-observation and robot-action tokens during inference, with actions attending to predicted futures before receding-horizon execution; evaluates control success on four SurRoL tasks, not standalone future-video prediction fidelity.</p>
  </details>

- (*Life AI'26*) **Diffusion-Pref: Diffusion World Model Guided Zero-Shot Preference Learning for Safe Glucose Control in Type 1 Diabetes**
  [[📝 Paper](https://www.sciltp.com/journals/lifeai/articles/2604003779)] [[💻 Code](https://github.com/aussie-bzhang/Diffusion-Pref)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Control` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates six-hour glucose trajectories conditioned on glucose history, meal context, and insulin actions, using sampled outcomes to construct preferences for an offline dosing policy; OhioT1DM forecasting and model-based policy evaluation do not establish clinical treatment safety or efficacy.</p>
  </details>

- (*npj Syst Biol Appl'26*) **Learning Patient-Specific Spatial Biomarker Dynamics via Operator Learning for Alzheimer's Disease Progression**
  [[📝 Paper](https://doi.org/10.1038/s41540-026-00719-x)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42082519/)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Mechanistic + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns nonlinear biomarker reaction operators and advances patient-specific amyloid, tau, and neurodegeneration states through numerical time stepping, evaluating subsequent ADNI PET visits; added anti-amyloid and anti-tau control terms support hypothetical treatment optimization, not clinically validated treatment effects.</p>
  </details>

- (*AISTATS'26*) **Bayesian Inverse Transition Learning: Learning Dynamics from Near-Optimal Trajectories**
  [[📝 Paper](https://proceedings.mlr.press/v300/benac26a.html)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>BITL infers a posterior over action-conditioned state-transition matrices and solves the resulting decision models for treatment policies; the medical experiment uses MIMIC-IV hypotension trajectories with fluid and vasopressor actions, assessing offline policy agreement and reward transfer rather than clinical outcomes.</p>
  </details>

- (*arXiv'26*) **FlatASCEND: Autoregressive Clinical Sequence Generation with Continuous Time Prediction and Association-Based Pharmacological Testing**
  [[📝 Paper](https://arxiv.org/abs/2605.04071)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Autoregressively appends clinical events and elapsed times to patient-specific prefixes, evaluating free-running trajectories on MIMIC-IV and INSPECT; medication-token experiments test observational associations and explicitly do not establish causal pharmacological responses.</p>
  </details>

- (*arXiv'26*) **Stable Long-Horizon Neural ODE Reduced-Order Models via Learned Feedback for Biological Growth and Remodeling**
  [[📝 Paper](https://arxiv.org/abs/2604.13820)] [[💻 Code](https://github.com/joel-laudo/TE-skin-NODE-ROM)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal + Mechanistic + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Advances reduced skin-displacement and growth states under tissue-expander inflation histories using neural ODE dynamics with learned growth feedback; evaluates long-horizon surgical tissue-expansion rollouts against held-out finite-element simulations, not clinical healing outcomes.</p>
  </details>

- (*bioRxiv'26*) **OPTIMIS: Optimizing Personalized Therapies through Integrated Multiscale Intelligent Simulation**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.03.24.713941v1)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41929084/)] [[💻 Code](https://github.com/wujah/OPTIMIS)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Mechanistic + Action-conditioned` · `Capability: Simulate + Control` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Couples stochastic receptor signaling to neural-ODE tumor, CAR-T, and cytokine dynamics, then trains a dosing policy through treatment-conditioned rollouts; held-out evaluation uses synthetic patient cohorts and does not demonstrate clinical CAR-T treatment efficacy.</p>
  </details>

- (*AAAI'26*) **Bootstrapping Personalized Insulin Therapy via Model-Based Reinforcement Learning: An In Silico Study**
  [[📝 Paper](https://ojs.aaai.org/index.php/AAAI/article/view/41160)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Transfers patient-matched LSTM glucose dynamics and recursively simulates insulin-conditioned trajectories for H-step Deep Dyna-Q policy learning; dosing policies are evaluated in Simglucose, while real-data validation tests glucose prediction for one OhioT1DM participant only.</p>
  </details>

- (*arXiv'26*) **Uni-Flow: A Unified Autoregressive-Diffusion Model for Complex Multiscale Flows**
  [[📝 Paper](https://arxiv.org/abs/2602.15592)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Combines autoregressive latent dynamics with diffusion-based spatial refinement; its medical experiment rolls patient-specific aortic-coarctation surface-pressure fields across multiple cardiac cycles and compares them with high-fidelity hemodynamic simulations.</p>
  </details>

- (*arXiv'26*) **High-Fidelity Longitudinal Patient Simulation Using Real-World Data**
  [[📝 Paper](https://arxiv.org/abs/2601.17310)] [[💻 Code](https://github.com/yuakagi/Watcher)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Watcher autoregressively advances a patient timeline through clinical events, timestamps, and numeric laboratory results from an observed prefix; evaluates multi-day Monte Carlo trajectories and derived risks on temporally held-out hospital records, without causal treatment simulation.</p>
  </details>

- (*Comput Biol Med'26*) **Liquid Fourier Latent Dynamics Networks for Fast GPU-Based Numerical Simulations in Computational Cardiology**
  [[📝 Paper](https://doi.org/10.1016/j.compbiomed.2025.111355)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41338030/)] [[📝 Preprint](https://arxiv.org/abs/2408.09818)] [[💻 Code](https://github.com/StanfordCBCL/LFLDNets)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>LFLDNets evolve compact recurrent physiological states and reconstruct three-dimensional electrophysiology or flow fields, evaluating complete cardiac-cycle trajectories under held-out parameters and boundary conditions against numerical solvers; the journal article appeared online in December 2025.</p>
  </details>

- (*arXiv'26*) **Intervention-Aware Clinical World Model for Post-Op Outcome Forecasting in Cardiology**
  [[📝 Paper](https://arxiv.org/abs/2608.13518)] [[💻 Code](https://github.com/cys1102/af-blanking-world-model)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Recurrently advances an MRI-derived atrial latent state through ablation, clinical events, and elapsed-time drift to forecast scar extent and recurrence in DECAAF-II; input-editing experiments are associational sensitivity tests, not causal treatment counterfactuals.</p>
  </details>

- (*arXiv'26*) **S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation**
  [[📝 Paper](https://arxiv.org/abs/2608.13103)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Simulate + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Combines action-conditioned DreamerV3 dynamics with chained event-level state, duration, and reward predictions to train hierarchical policies in imagination, evaluating sequential surgical peg transfers and recovery from induced drops in SurRoL.</p>
  </details>

- (*bioRxiv'26*) **A Physics-Inspired Classical Digital Twin of the Cell: A Composite Multi-Clock Port-Hamiltonian Neural Network Learned from Multi-Omic Circadian Data**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.07.11.737972v3)] [[💻 Code](https://github.com/quantum-omics/Classical-Virtual-Omics)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Mechanistic` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a graph-neural port-Hamiltonian vector field with a phase coordinate per molecular species and integrates it to advance multi-omic cell states; held-out-segment forecasting and thermodynamic-stability checks are reported alongside near-chance interaction-edge recovery, and the imposed port-Hamiltonian form supplies strong structural constraints.</p>
  </details>

- (*arXiv'26*) **Optimal Stimulation Sites Are Not the Most Affected: Personalised Models of Resting-State fMRI in Alzheimer's Disease**
  [[📝 Paper](https://arxiv.org/abs/2607.24356)] [[💻 Code](https://github.com/cristianocapone/AD-reservoir-FC-stimulation)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Counterfactual + Plan + Control` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Fits subject-specific free-running fMRI dynamics, applies candidate focal drives to virtual patients, selects individual stimulation targets, and validates a causally informed real-time closed-loop controller.</p>
  </details>

- (*arXiv'26*) **CrossScope: A Role-Asymmetric World Model for Joint Dual-Scope Surgical Video Prediction**
  [[📝 Paper](https://arxiv.org/abs/2608.03211)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Spatial/view` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Jointly predicts eight future Mother- and Child-scope frames from synchronized ERCP observations and causal history, with evaluation on phantom and patient-held-out real procedures.</p>
  </details>

- (*MICCAI'26 Workshop*) **Automatic Patient-Specific Microwave Ablation Planning Accelerated by a Physics-Guided Deep Learning Model**
  [[📝 Paper](https://arxiv.org/abs/2608.03086)]
  **Metadata:** `State: Anatomy` · `Dynamics: Mechanistic + Action-conditioned` · `Capability: Simulate + Counterfactual + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns an anatomy- and action-conditioned forward surrogate of post-ablation regions from multiphysics simulations, then repeatedly queries it to optimize antenna trajectory, power, and duration; evaluation includes 13 unseen planning cases. This predicts a single intervention outcome, not recursive temperature or tissue-damage dynamics, and does not establish prospective clinical benefit.</p>
  </details>

- (*arXiv'26*) **NeuroWorld: A Latent Brain World Model for Stimulus-Conditioned Human Brain Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2608.01773)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns causal stimulus-conditioned latent brain transitions and autoregressively rolls them out into subject-specific whole-brain fMRI trajectories over multiple future time points.</p>
  </details>

- (*arXiv'26*) **EndoWAM: A Grounded World-Action Model for Generalizable Endoscopic Navigation**
  [[📝 Paper](https://arxiv.org/abs/2608.01221)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Trains a video dynamics prior and future-target generator over endoscopic states, with the predictive representation evaluated in closed-loop physical-phantom navigation across three procedures.</p>
  </details>

- (*MICCAI'26 Workshop*) **Anticipatory Digital Twins for Online Head-and-Neck Adaptive Proton Therapy via Foundation-Model Registration**
  [[📝 Paper](https://arxiv.org/abs/2608.00831)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal + Spatial/view` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Transfers longitudinal anatomical change through a learned registration model to forecast patient-specific treatment-day CT states and contours before image acquisition.</p>
  </details>

- (*arXiv'26*) **A Digital-Twin Framework for Forecasting Treatment-Day Imaging with Contour Uncertainty in Adaptive Proton Radiotherapy**
  [[📝 Paper](https://arxiv.org/abs/2609.24725)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal + Spatial/view` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Extends the preceding cross-patient deformation-transfer method to an ensemble of future CT and contour states with directional forecast uncertainty, evaluated against later treatment CTs; its library-only contour center did not improve on the planning contour.</p>
  </details>

- (*arXiv'26*) **Failure Detection for Surgical Robot Imitation Policies via Flow-Matching World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2607.27511)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns nominal multi-step visual transitions conditioned on surgical-robot actions and detects failures from inconsistencies between predicted and realized endpoint states in simulated and real dVRK tasks.</p>
  </details>

- (*arXiv'26*) **Action-Conditioned World Model for Goal Plane Probe Guidance in Robotic Ultrasound**
  [[📝 Paper](https://arxiv.org/abs/2607.21918)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Forecast + Simulate + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts future ultrasound states under candidate 6-DoF probe motions, uses the frozen model as an internal simulator for policy learning, and validates closed-loop carotid and thyroid guidance.</p>
  </details>

- (*arXiv'26*) **A Diffusion-Model Subpopulation Digital Twin for Mobile Health Deployment: A Case Study on the HeartSteps Intervention**
  [[📝 Paper](https://arxiv.org/abs/2607.21403)]
  **Metadata:** `State: Population` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Uses causal temporal kernels and prefix-preserving diffusion updates to generate hourly behavior trajectories under sequential mobile-health actions; observed-action trajectory fidelity is evaluated, without establishing causal effects or clinical benefit of new policies.</p>
  </details>

- (*arXiv'26*) **Enhancing Personalized Bladder Cancer Treatment Through Reinforcement Learning: A Recurrent Patient State Transition Decision Support Framework**
  [[📝 Paper](https://arxiv.org/abs/2607.16916)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns treatment-conditioned recurrent bladder-cancer state transitions from historical observations and uses recursive simulated trajectories for DQN planning; validation is confined to the learned simulator.</p>
  </details>

- (*arXiv'26*) **AI-Augmented Adaptive Digital Twin Modeling for Brain Tumor Evolution Prediction and Treatment Scheduling**
  [[📝 Paper](https://arxiv.org/abs/2607.13877)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Mechanistic + Action-conditioned` · `Capability: Forecast + Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a 3D neural residual that corrects a mechanistic reaction-diffusion backbone during treatment-conditioned recursive tumor rollouts, with patient-specific online updates and MPC scheduling; evaluation uses patient-data-informed synthetic trajectories, not observed longitudinal treatment outcomes.</p>
  </details>

- (*arXiv'26*) **EHR-MPC: Inference-Time Control for Sepsis Treatment with Generative Patient Digital Twins**
  [[📝 Paper](https://arxiv.org/abs/2607.08793)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Recursively generates future clinical states under candidate treatment tokens and uses those rollouts for sepsis MPC; retrospective off-policy estimates and outcomes inside the learned simulator do not establish prospective treatment efficacy.</p>
  </details>

- (*arXiv'26*) **Personalized 4D Whole-Heart Mesh Reconstruction from Cine MRI via Multi-Scale Temporal Modeling and Differentiable Contour Rendering**
  [[📝 Paper](https://arxiv.org/abs/2607.01952)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Reconstructs and predicts patient-specific 3D cardiac geometry as a continuous trajectory through the cardiac cycle.</p>
  </details>

- (*Phys Med Biol'26*) **A Digital Twin Framework for Adaptive Treatment Planning in Radiotherapy**
  [[📝 Paper](https://doi.org/10.1088/1361-6560/ae835a)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42361838/)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal + Spatial/view` · `Capability: Forecast + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Transfers image-registration deformations to forecast plausible treatment-day anatomies and construct adaptive radiotherapy plans; retrospective selection and reoptimization use daily CBCT, without a biological tumor-response or radiation-action transition model.</p>
  </details>

- (*arXiv'26*) **Neural Operator-Based Digital Twins for Modeling Amyloid-Beta and Tau Propagation and Treatment Optimization in Alzheimer's Disease**
  [[📝 Paper](https://arxiv.org/abs/2606.25185)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Mechanistic + Action-conditioned` · `Capability: Simulate + Counterfactual + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns spatial amyloid/tau reaction-diffusion dynamics and projects alternative treatment schedules through optimal control; biomarker trajectory evaluation does not validate clinical responses to those hypothetical controls.</p>
  </details>

- (*arXiv'26*) **OphthaDT: Generative Digital Twins for Forecasting Visual Acuity Trajectories in Ophthalmology**
  [[📝 Paper](https://arxiv.org/abs/2606.22101)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates multi-horizon visual-acuity forecasts from serialized patient histories and evaluates held-out patients across four clinical-trial datasets; treatment-conditioned causal simulation or planning is not demonstrated.</p>
  </details>

- (*arXiv'26*) **SurgVista: Long-Horizon Surgical World Modeling with Plausible Instrument-Tissue Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2606.19889)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts long-horizon surgical video states conditioned on actions while modeling instrument-tissue interactions.</p>
  </details>

- (*arXiv'26*) **DreamReg: Belief-Driven World Model for 2D-3D Ultrasound Registration**
  [[📝 Paper](https://arxiv.org/abs/2606.18825)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns probe-motion-conditioned latent dynamics and imagines future observations for registration planning.</p>
  </details>

- (*arXiv'26*) **Learning Cardiac Electrophysiology Digital Twins Through Agentic Discovery of Hybrid Structure**
  [[📝 Paper](https://arxiv.org/abs/2606.18154)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Mechanistic` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Discovers reaction equations and neural diffusion structures that roll out cardiac electrophysiology, evaluated on synthetic models and animal electrograms; personalized human clinical deployment is not established.</p>
  </details>

- (*arXiv'26*) **Treatment Response Optimized Clinical Decision Support AI System via Digital Twin Simulation**
  [[📝 Paper](https://arxiv.org/abs/2606.17405)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns explicit residual next-state updates, performs multi-step treatment-conditioned rollouts, and evaluates an offline decision policy; synthetic and retrospective experiments with in-model rewards do not establish causal clinical treatment benefit.</p>
  </details>

- (*Comput Biol Med'26*) **Causal Counterfactual Simulation for Treatment Decisions in Multimodal Lung Disease Data**
  [[📝 Paper](https://doi.org/10.1016/j.compbiomed.2026.111807)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42275812/)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Models longitudinal lung state transitions and generates treatment counterfactuals across imaging and clinical data.</p>
  </details>

- (*arXiv'26*) **Data-Driven Modeling and Predictive Control of Chronic Diseases: An Ulcerative Colitis Application**
  [[📝 Paper](https://arxiv.org/abs/2610.04242)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Identifies a continuous-time Markov chain with state- and treatment-dependent transition rates from a single-center cohort of more than 3,000 ulcerative colitis records, then uses it inside model-predictive control to choose therapies; ten-patient closed-loop simulations are comparable to observed care in all cases but at or below it in most realizations for only four, and the policy is not clinically deployed.</p>
  </details>

- (*arXiv'26*) **Transition-Based Digital Twin Modelling for Alzheimer's Disease under Sparse Longitudinal Data**
  [[📝 Paper](https://arxiv.org/abs/2606.09671)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns adjacent-visit MMSE and diagnosis prediction and evaluates longer-horizon forecasts; FAQ and hippocampal-volume what-if changes are covariate sensitivity analyses rather than identified treatment counterfactuals.</p>
  </details>

- (*bioRxiv'26*) **U-Pert: Unbalanced Perturbation Dynamics For Cell Fate Design**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.06.30.735555v1)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns context-aware perturbation dynamics over cell states and abundances for forward simulation and inverse intervention design.</p>
  </details>

- (*arXiv'26*) **Chreode: A Cell World Model for One-Step Temporal Dynamics and Perturbation Prediction**
  [[📝 Paper](https://arxiv.org/abs/2605.28111)] [[💻 Code](https://github.com/mufanq/Chreode)] [[🌐 Weights](https://huggingface.co/MufanQiu/chreode-pretrained)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code + Weights`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts cell-state transitions across time and perturbations rather than only embedding static transcriptomes.</p>
  </details>

- (*IEEE JBHI'26*) **TwinRL-Onco: A World Model-Empowered Digital Twin Framework with Hierarchical Reinforcement Learning for Venetoclax Resistance Trajectory Prediction and Adaptive Therapy Optimization in Chronic Lymphocytic Leukemia**
  [[📝 Paper](https://doi.org/10.1109/JBHI.2026.3696685)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42184194/)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>The primary abstract reports recurrent state-space dynamics, Monte Carlo resistance trajectories, and hierarchical therapy optimization; its 0.917 AUROC concerns simulated 12-month progression, while full methods and clinical predictive validity remain unverified in this audit.</p>
  </details>

- (*arXiv'26*) **ChronoMedicalWorld: A Medical World Model for Learning Patient Trajectories from Longitudinal Care Data**
  [[📝 Paper](https://arxiv.org/abs/2605.21963)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Recurrently rolls patient states forward under clinical actions over longitudinal care trajectories.</p>
  </details>

- (*arXiv'26*) **ECG-WM: A Physiology-Informed ECG World Model for Clinical Intervention Simulation**
  [[📝 Paper](https://arxiv.org/abs/2605.17580)] [[🌐 Project](https://chenzk202212.github.io/ECG_World_Model/)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Counterfactual` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts post-intervention ECG trajectories from pre-intervention physiological state and treatment context.</p>
  </details>

- (*arXiv'26*) **Toward World Modeling of Physiological Signals with Chaos-Theoretic Balancing and Latent Dynamics (NormWear-2)**
  [[📝 Paper](https://arxiv.org/abs/2605.15465)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns latent dynamics of multivariate physiological signals and rolls them forward under intervention context.</p>
  </details>

- (*arXiv'26*) **Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model**
  [[📝 Paper](https://arxiv.org/abs/2605.14723)] [[💻 Code](https://github.com/FreedomIntelligence/SepsisAgent)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Provides an interactive sepsis world model that simulates candidate treatment effects for an LLM decision agent.</p>
  </details>

- (*arXiv'26*) **MolWorld: Molecule World Models for Actionable Molecular Optimization**
  [[📝 Paper](https://arxiv.org/abs/2605.08954)]
  **Metadata:** `State: Molecule` · `Dynamics: Event sequence + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Models molecule optimization as sequential local state transformations and plans actionable editing trajectories.</p>
  </details>

- (*arXiv'26*) **Simulating Clinical Interventions with a Generative Multimodal Model of Human Physiology (HealthFormer)**
  [[📝 Paper](https://arxiv.org/abs/2604.27899)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates multimodal physiological trajectories and simulates how clinical interventions alter future patient states.</p>
  </details>

- (*arXiv'26*) **Beyond Patient Invariance: Learning Cardiac Dynamics via Action-Conditioned JEPAs**
  [[📝 Paper](https://arxiv.org/abs/2604.22618)] [[💻 Code](https://github.com/cljosegfer/lesaude-dynamics)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts future cardiac electrophysiology states in latent space conditioned on disease-onset actions.</p>
  </details>

- (*arXiv'26*) **Toward Safe Autonomous Robotic Endovascular Interventions using World Models**
  [[📝 Paper](https://arxiv.org/abs/2604.20151)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns endovascular environment dynamics and uses imagined rollouts for TD-MPC2 catheter control.</p>
  </details>

- (*arXiv'26*) **Open-H-Embodiment: A Large-Scale Dataset for Enabling Foundation Models in Medical Robotics**
  [[📝 Paper](https://arxiv.org/abs/2604.21017)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Surgical-Simulator)] [[💻 Code](https://github.com/NVIDIA-Medtech/Cosmos-H-Surgical-Simulator)] [[🌐 Project](https://open-h.github.io/open-h-embodiment/)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate` · `Assets: Code + Weights + Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Beyond releasing data, it trains an action-conditioned surgical simulator that predicts multi-embodiment procedure rollouts.</p>
  </details>

- (*arXiv'26*) **Lingshu-Cell: A Generative Cellular World Model for Transcriptome Modeling Toward Virtual Cells**
  [[📝 Paper](https://arxiv.org/abs/2603.25240)]
  **Metadata:** `State: Cell` · `Dynamics: Action-conditioned` · `Capability: Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates perturbation-conditioned distributions of future cellular transcriptomic states.</p>
  </details>

- (*arXiv'26*) **EyeWorld: A Generative World Model of Ocular State and Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2603.14039)]
  **Metadata:** `State: Anatomy` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns time-conditioned transitions of ocular state for longitudinal disease progression simulation.</p>
  </details>

- (*arXiv'26*) **SAW: Toward a Surgical Action World Model via Controllable and Scalable Video Generation**
  [[📝 Paper](https://arxiv.org/abs/2603.13024)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates future surgical states conditioned on tool trajectories and procedure actions.</p>
  </details>

- (*ICLR'26 Rejected*) **Unified Surgical World Model for Structured Understanding, Long-Horizon Prediction, and Fine-Grained Generation**
  [[📝 Paper](https://openreview.net/forum?id=Kk9t5empEf)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns action-aware surgical transitions for long-horizon trajectory prediction and controllable scene evolution.</p>
  </details>

- (*MIDL'26 rejected*) **Learning Action-Conditioned World Models for Cataract Surgery from Unlabeled Videos (SurgWorld)**
  [[📝 Paper](https://openreview.net/forum?id=aYQYOVm2AB)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts latent cataract-surgery state transitions conditioned on inferred atomic action tokens.</p>
  </details>

- (*arXiv'26*) **Brain-WM: Brain Glioblastoma World Model**
  [[📝 Paper](https://arxiv.org/abs/2603.07562)] [[💻 Code](https://github.com/thibault-wch/Brain-GBM-world-model)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Counterfactual` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Simulates coupled tumor-treatment evolution and generates future MRI states under therapy scenarios.</p>
  </details>

- (*bioRxiv'26*) **Towards building a World Model to simulate perturbation-induced cellular dynamics by AlphaCell**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns continuous cellular-state dynamics from large-scale perturbation data and simulates unseen responses.</p>
  </details>

- (*CVPR'26*) **MRI Contrast Enhancement Kinetics World Model**
  [[📝 Paper](https://arxiv.org/abs/2602.19285)] [[💻 Code](https://github.com/DD0922/MRI-Contrast-Enhancement-Kinetics-World-Model)]
  **Metadata:** `State: Medical image` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a time-conditioned mapping from a non-contrast MRI to later contrast-enhanced image states and evaluates temporal enhancement curves on two datasets; direct time-indexed generation is not a recursive pharmacokinetic model or discovery of mechanistic equations.</p>
  </details>

- (*arXiv'26*) **EHRWorld: A Patient-Centric Medical World Model for Long-Horizon Clinical Trajectories**
  [[📝 Paper](https://arxiv.org/abs/2602.03569)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Autoregressively simulates long-horizon patient trajectories under sequential clinical interventions.</p>
  </details>

- (*AI Medicine'26*) **World Model Enhanced Offline Reinforcement Learning for Sequential Intervention Optimization in Acute Kidney Injury**
  [[📝 Paper](https://www.sciltp.com/journals/aim/articles/2602002965)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns AKI patient-state dynamics and uses model-generated transitions to optimize sequential interventions offline.</p>
  </details>

- (*arXiv'26*) **Generating Counterfactual Patient Timelines from Real-World Data**
  [[📝 Paper](https://arxiv.org/abs/2604.02337)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Autoregressively generates alternative patient-event timelines after perturbing baseline covariates such as age, C-reactive protein, and serum creatinine, then checks that simulated seven-day outcomes reproduce known clinical associations; treatment choices are not the counterfactual action, and the validation is retrospective.</p>
  </details>

- (*arXiv'26*) **Policy4OOD: A Knowledge-Guided World Model for Policy Intervention Simulation against the Opioid Overdose Crisis**
  [[📝 Paper](https://arxiv.org/abs/2602.12373)]
  **Metadata:** `State: Population` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Simulates spatiotemporal overdose dynamics under policy actions and searches intervention plans with model rollouts.</p>
  </details>

- (*arXiv'26*) **BLINK: Behavioral Latent Modeling of NK Cell Cytotoxicity**
  [[📝 Paper](https://arxiv.org/abs/2603.05110)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Recurrently models latent NK-cell and tumor interaction dynamics over time.</p>
  </details>

- (*arXiv'26*) **RAVEN: Scaling Recurrence-Aware Foundation Models for Clinical Records via Next-Visit Prediction**
  [[📝 Paper](https://arxiv.org/abs/2603.24562)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates recurrent next-visit clinical events to roll longitudinal patient records forward.</p>
  </details>

### 2025

- (*J Neuroeng Rehabil'25*) **Towards AI-Based Precision Rehabilitation via Contextual Model-Based Reinforcement Learning**
  [[📝 Paper](https://doi.org/10.1186/s12984-025-01771-0)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41419889/)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>PSCRL updates a Bayesian model of patient motor recovery and uses its dose-dependent state transitions in constrained sequential planning; the personalized rehabilitation experiments involve 150 synthetic patients, not a clinical treatment trial.</p>
  </details>

- (*Sci Adv'25*) **Multiscale Mathematical Model-Informed Reinforcement Learning Optimizes Combination Treatment Scheduling in Glioblastoma Evolution**
  [[📝 Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13155510/)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/40779623/)] [[💻 Code](https://github.com/SunXQlab/M4RL)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Mechanistic + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns a physics-informed neural surrogate of tumor-cell density distribution evolution from agent-based simulations, uses it for treatment-scheduling RL, and compares an independent switch regimen with simulations and mouse survival observations. The Fokker-Planck structure is prescribed, and optimized regimen benefits are not clinical-trial results.</p>
  </details>

- (*Nat Mach Intell'25*) **Model-Based Reinforcement Learning for Ultrasound-Driven Autonomous Microrobots**
  [[📝 Paper](https://doi.org/10.1038/s42256-025-01054-2)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/40709099/)] [[💻 Code](https://github.com/M-Medany/Model-Based-Reinforcement-Learning-for-Ultrasound-Driven-Autonomous-Microrobots)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Control` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns recurrent image-based dynamics for ultrasound-actuated microrobots and trains control policies on imagined trajectories; evaluates physical navigation in artificial vascular channels under static and flowing conditions, not in-vivo drug delivery.</p>
  </details>

- (*npj Digit Med'25*) **Digital Twin Brain Simulator for Real-Time Consciousness Monitoring and Virtual Intervention Using Primate Electrocorticogram Data**
  [[📝 Paper](https://doi.org/10.1038/s41746-025-01444-1)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/39929926/)]
  **Metadata:** `State: Physiology` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns hierarchical variational recurrent ECoG dynamics from awake and anesthetized primates, generating future signals and freely evolving trajectories after latent-state perturbations; latent manipulation is not a calibrated anesthetic-dose intervention model.</p>
  </details>

- (*arXiv'25*) **Cosmos-H-Surgical: Learning Surgical Robot Policies from Videos via World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2512.23162)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Surgical-Simulator)] [[💻 Code](https://github.com/nvidia-cosmos/cosmos-cookbook)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Control` · `Assets: Code + Weights`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates action-conditioned surgical video rollouts and uses them to learn robot policies.</p>
  </details>

- (*arXiv'25*) **VCWorld: A Biological World Model for Virtual Cell Simulation**
  [[📝 Paper](https://arxiv.org/abs/2512.00306)]
  **Metadata:** `State: Cell` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Counterfactual` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Reproduces perturbation-induced signaling cascades as stepwise cellular-state transitions.</p>
  </details>

- (*arXiv'25*) **Evolving Diagnostic Agents in a Virtual Clinical Environment**
  [[📝 Paper](https://arxiv.org/abs/2510.24654)]
  **Metadata:** `State: Clinical workflow` · `Dynamics: Event sequence + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Implements an interactive virtual patient environment whose evolving observations support closed-loop diagnostic policy learning.</p>
  </details>

- (*arXiv'25*) **Cosmos-Surg-dVRK: World Foundation Model-based Automated Online Evaluation of Surgical Robot Policy Learning**
  [[📝 Paper](https://arxiv.org/abs/2510.16240)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Simulates action-conditioned surgical robot trajectories for online policy evaluation.</p>
  </details>

- (*NPJ Digit Med'25*) **Large Language Models Forecast Patient Health Trajectories Enabling Digital Twins**
  [[📝 Paper](https://doi.org/10.1038/s41746-025-02004-3)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41034564/)] [[💻 Code](https://github.com/MendenLab/DT-GPT)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal` · `Capability: Forecast` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates specified future laboratory and clinical-measurement trajectories from serialized patient histories across lung-cancer, ICU, and Alzheimer datasets; these observational forecasts do not demonstrate a generic clinical-event simulator or treatment-conditioned rollout.</p>
  </details>

- (*MICCAI'25*) **World Model for AI Autonomous Navigation in Mechanical Thrombectomy**
  [[📝 Paper](https://arxiv.org/abs/2509.25518)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns endovascular transition dynamics and plans thrombectomy navigation through imagined trajectories.</p>
  </details>

- (*arXiv'25*) **medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support**
  [[📝 Paper](https://arxiv.org/abs/2505.19785)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns latent patient dynamics and trains treatment policies on imagined EHR trajectories.</p>
  </details>

- (*arXiv'25*) **Generative Medical Event Models Improve with Scale (CoMET)**
  [[📝 Paper](https://arxiv.org/abs/2508.12104)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Event sequence` · `Capability: Forecast + Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Autoregressively generates successive medical events to simulate longitudinal patient trajectories.</p>
  </details>

- (*arXiv'25*) **Visuomotor Grasping with World Models for Surgical Robots**
  [[📝 Paper](https://arxiv.org/abs/2508.11200)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns action-conditioned surgical grasping dynamics for model-based visuomotor control.</p>
  </details>

- (*ICCV'25*) **Medical World Model: Generative Simulation of Tumor Evolution for Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2506.02327)] [[💻 Code](https://github.com/scott-yjyang/MeWM)] [[🌐 Project](https://yijun-yang.github.io/MeWM/)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate + Plan` · `Assets: Code + Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates treatment-conditioned tumor evolution trajectories for counterfactual planning.</p>
  </details>

- (*CVPR'25*) **EchoWorld: Learning Motion-Aware World Models for Echocardiography Probe Guidance**
  [[📝 Paper](https://arxiv.org/abs/2504.13065)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Forecast + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts echocardiographic observations under probe motions for closed-loop guidance.</p>
  </details>

- (*arXiv'25*) **Towards Suturing World Models: Learning Predictive Models for Robotic Surgical Tasks**
  [[📝 Paper](https://arxiv.org/abs/2503.12531)] [[🌐 Project](https://mkturkcan.github.io/suturingmodels/)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Project`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns sub-stitch spatiotemporal dynamics to predict future states of robotic suturing.</p>
  </details>

- (*MICCAI Workshop'25*) **Surgical Vision World Model**
  [[📝 Paper](https://arxiv.org/abs/2503.02904)] [[💻 Code](https://github.com/bhattarailab/Surgical-Vision-World-Model)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns latent surgical actions and action-controlled future-video dynamics.</p>
  </details>

- (*arXiv'25*) **MM-DADM: Multimodal Drug-Aware Diffusion Model for Virtual Clinical Trials**
  [[📝 Paper](https://arxiv.org/abs/2502.07297)]
  **Metadata:** `State: Physiology` · `Dynamics: Action-conditioned` · `Capability: Simulate` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Generates individualized ECG waveforms conditioned on drug regimen, patient covariates, and nominal time point, using counterfactual augmentation to separate pharmacological from demographic variation; nine thousand ECGs across eight regimens support conditional synthesis, but this is not a recursive model of state evolution under changing treatment.</p>
  </details>

- (*MIDL'25*) **4D-VQ-GAN: A World Model for Synthesizing Medical Scans at Any Time Point for Personalized Disease Progression Modeling of Idiopathic Pulmonary Fibrosis**
  [[📝 Paper](https://openreview.net/forum?id=tU3IpPQCEc)] [[💻 Code](https://github.com/anzhao920/4DVQGAN)] [[📝 arXiv](https://arxiv.org/abs/2502.05713)]
  **Metadata:** `State: Medical image` · `Dynamics: Temporal` · `Capability: Forecast + Simulate` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Uses continuous-time latent dynamics to synthesize patient scans along disease-progression trajectories.</p>
  </details>

### 2024

- (*arXiv'24*) **Structure-aware World Model for Probe Guidance via Large-scale Self-supervised Pre-train**
  [[📝 Paper](https://arxiv.org/abs/2406.19756)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Forecast + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Predicts ultrasound-plane transitions conditioned on probe pose changes.</p>
  </details>

- (*MICCAI'24*) **Cardiac Copilot: Automatic Probe Guidance for Echocardiography with World Model** (introduces Cardiac Dreamer as the world model for cardiac spatial structures)
  [[📝 Paper](https://arxiv.org/abs/2406.13165)]
  **Metadata:** `State: Medical image` · `Dynamics: Spatial/view + Action-conditioned` · `Capability: Simulate + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Uses Cardiac Dreamer to simulate spatial observation changes under probe actions for navigation.</p>
  </details>

- (*arXiv'24*) **World Models for General Surgical Grasping**
  [[📝 Paper](https://arxiv.org/abs/2405.17940)]
  **Metadata:** `State: Procedure/Robot` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan + Control` · `Assets: Paper only`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns surgical grasping transition dynamics and plans robot actions with model-based reinforcement learning.</p>
  </details>

---

## 🧭 By Topic

> A complementary topic-wise view.

### Medical Imaging and Radiology

- (*arXiv'26*) **State of Mind: Learning and Evaluating World Models of Naturalistic Brain Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2611.28508)] [[💻 Code](https://github.com/yuxiangwei0808/State-of-Mind)] [[🌐 Weights](https://huggingface.co/stanjsx/Spectator)] [[🌐 Project](https://yuxiangwei0808.github.io/State-of-Mind/)]

- (*arXiv'26*) **MR-World: An Evidence Dynamics World Model for Active Multi-Task MRI Understanding**
  [[📝 Paper](https://arxiv.org/abs/2612.19482)]

- (*arXiv'26*) **DCC-WM: Demasking Causal Construction for Image-Guided Action Planning in Medical Robotics**
  [[📝 Paper](https://arxiv.org/abs/2612.38998)]

- (*arXiv'26*) **MedDriftWM: One-Step Medical World Models via Multi-Positive Drifting for Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2612.33778)]

- (*arXiv'26*) **HistoDelta: Forecasting Serial Histology by Learning Only What Changes**
  [[📝 Paper](https://arxiv.org/abs/2612.31846)] [[🌐 Project](https://vanlinlin.github.io/HistoDelta/)]

- (*Medical Image Analysis'26*) **QCC-WM: Linking Macro-State Dynamics and Visual Generation via Quotient Causal Construction**
  [[📝 Paper](https://arxiv.org/abs/2611.12353)] [[📝 DOI](https://doi.org/10.1016/j.media.2026.104391)]

- (*arXiv'26*) **CoRe-WM: Conditioned Response-State World Modeling for Longitudinal Treatment-Response Prediction in Breast DCE-MRI**
  [[📝 Paper](https://arxiv.org/abs/2610.25333)]

- (*arXiv'26*) **A Physics-Grounded World Model of Brain Tissue: Rendering, Inverting and Intervening on Microstructure in MRI**
  [[📝 Paper](https://arxiv.org/abs/2612.02861)]

- (*arXiv'26*) **VoxLQ: Longitudinal Brain MRI Interpolation with Actual Follow-Up Intervals and Native 3D Quadratic Deformation**
  [[📝 Paper](https://arxiv.org/abs/2612.02957)]

- (*arXiv'26*) **VESALIUS: A Generalist World Model of Human Anatomy from Sparse Medical Observations**
  [[📝 Paper](https://arxiv.org/abs/2612.04833)] [[🌐 Project](https://vesalius.pai-healthcare.com)]

- (*arXiv'26*) **GeXCo: Geometry-Aware World Model Conditioning for Biplanar X-ray-to-CT Reconstruction**
  [[📝 Paper](https://arxiv.org/abs/2612.05724)] [[💻 Code](https://github.com/danielemolino/GeXCo)]

- (*arXiv'26*) **ColonoWorld: Camera-Controlled Full-Procedure Colonoscopy Video Generation**
  [[📝 Paper](https://arxiv.org/abs/2611.30372)] [[💻 Code](https://github.com/AIDASLab/ColonoWorld)] [[🌐 Project](https://aidaslab.github.io/ColonoWorld/)]

- (*arXiv'26*) **SonoAtlasWorld: Anatomy-Grounded Ultrasound World Models for Wide-Range Scanning**
  [[📝 Paper](https://arxiv.org/abs/2611.26867)] [[🌐 Project](https://sonoatlasworld.github.io/SonoAtlasWorld/)]

- (*arXiv'26*) **PhysCARD: Physics-Grounded Reaction-Diffusion Learning for Long-Horizon Electrophysiology Simulation in Cardiac Digital Twins**
  [[📝 Paper](https://arxiv.org/abs/2611.39819)]

- (*arXiv'26*) **Beyond Pose Control: Anatomically Consistent Ultrasound Video Generation**
  [[📝 Paper](https://arxiv.org/abs/2611.34622)]

- (*bioRxiv'26*) **Counterfactual aging in individual digital twin brains uncovers a latent dimension of resilience to aging**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.18.767485v1)]

- (*arXiv'26*) **AG-JEPA: Anatomically Guided Joint Embedding Predictive Architecture for Neurodegenerative Representation Learning**
  [[📝 Paper](https://arxiv.org/abs/2611.18097)]

- (*medRxiv'26*) **Prediction of Subsolid Pulmonary Nodule Evolution from Baseline CT Using Temporal Imaging Models**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.08.12.26360292v2)]

- (*arXiv'26*) **DuoPIC: Uncertainty-Aware Voxel-Level Digital Twins of Cerebral Perfusion with Transport PDEs in Acute Stroke**
  [[📝 Paper](https://arxiv.org/abs/2610.33071)] [[💻 Code](https://github.com/detinatran/duopic)]

- (*arXiv'26*) **Saga: an in silico ontology for a multimodal patient world model**
  [[📝 Paper](https://arxiv.org/abs/2610.33054)]

- (*arXiv'26*) **CaMeWM: A Causal Medical World Model for Generative Tumor Evolution and Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2610.26923)]

- (*arXiv'26*) **SonoWorld: Towards Interactive Pose-Controllable Ultrasound World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.19327)] [[🌐 Project](https://iclr2027anonymous.github.io/SonoWorld/)]

- (*arXiv'26*) **UltraWorld: Learning Interactive Ultrasound World Models from Untracked Clinical Videos with Acoustic Sampling Map**
  [[📝 Paper](https://arxiv.org/abs/2610.09785)] [[🌐 Project](https://ultraworld-project.github.io/)]

- (*arXiv'26*) **Scanning While Imagining: A Scene-Graph World Model for Robotic Ultrasound Navigation**
  [[📝 Paper](https://arxiv.org/abs/2609.32837)] [[🌐 Project](https://noseefood.github.io/us-sonograph-wm/)]

- (*arXiv'26*) **MUMINS: Metadata-conditioned Uncertainty-aware Medical Image Next-state Synthesis**
  [[📝 Paper](https://arxiv.org/abs/2609.17169)] [[💻 Code](https://github.com/aolivtous/MUMINS)] [[🌐 Project](https://aolivtous.github.io/publications/mumins.html)]

- (*arXiv'26*) **One Frame, Full Heartbeat: ECG-Free Cardiac Cine MRI Synthesis via Phase-Conditioned Flow Matching**
  [[📝 Paper](https://arxiv.org/abs/2610.09397)]

- (*arXiv'26*) **One Frame, Full Heartbeat: ECG-Free 4D Cardiac Cine MRI Synthesis via Radial-Decomposed Flow Matching**
  [[📝 Paper](https://arxiv.org/abs/2610.09185)]

- (*arXiv'26*) **An Uncertainty-Guided Digital Twin Framework for Online Adaptive Proton Therapy in Head and Neck Cancer: A Feasibility Study**
  [[📝 Paper](https://arxiv.org/abs/2609.39010)]

- (*arXiv'26*) **A Digital-Twin Framework for Forecasting Treatment-Day Imaging with Contour Uncertainty in Adaptive Proton Radiotherapy**
  [[📝 Paper](https://arxiv.org/abs/2609.24725)]

- (*npj Syst Biol Appl'26*) **Learning Patient-Specific Spatial Biomarker Dynamics via Operator Learning for Alzheimer's Disease Progression**
  [[📝 Paper](https://doi.org/10.1038/s41540-026-00719-x)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42082519/)]

- (*arXiv'26*) **Uni-Flow: A Unified Autoregressive-Diffusion Model for Complex Multiscale Flows**
  [[📝 Paper](https://arxiv.org/abs/2602.15592)]

- (*Comput Biol Med'26*) **Liquid Fourier Latent Dynamics Networks for Fast GPU-Based Numerical Simulations in Computational Cardiology**
  [[📝 Paper](https://doi.org/10.1016/j.compbiomed.2025.111355)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41338030/)] [[📝 Preprint](https://arxiv.org/abs/2408.09818)] [[💻 Code](https://github.com/StanfordCBCL/LFLDNets)]

- (*arXiv'26*) **Intervention-Aware Clinical World Model for Post-Op Outcome Forecasting in Cardiology**
  [[📝 Paper](https://arxiv.org/abs/2608.13518)] [[💻 Code](https://github.com/cys1102/af-blanking-world-model)]

- (*arXiv'26*) **NeuroWorld: A Latent Brain World Model for Stimulus-Conditioned Human Brain Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2608.01773)]

- (*arXiv'26*) **Action-Conditioned World Model for Goal Plane Probe Guidance in Robotic Ultrasound**
  [[📝 Paper](https://arxiv.org/abs/2607.21918)]

- (*arXiv'26*) **Personalized 4D Whole-Heart Mesh Reconstruction from Cine MRI via Multi-Scale Temporal Modeling and Differentiable Contour Rendering**
  [[📝 Paper](https://arxiv.org/abs/2607.01952)]

- (*arXiv'26*) **OphthaDT: Generative Digital Twins for Forecasting Visual Acuity Trajectories in Ophthalmology**
  [[📝 Paper](https://arxiv.org/abs/2606.22101)]

- (*arXiv'26*) **DreamReg: Belief-Driven World Model for 2D-3D Ultrasound Registration**
  [[📝 Paper](https://arxiv.org/abs/2606.18825)]

- (*arXiv'26*) **Learning Cardiac Electrophysiology Digital Twins Through Agentic Discovery of Hybrid Structure**
  [[📝 Paper](https://arxiv.org/abs/2606.18154)]

- (*arXiv'26*) **Beyond Patient Invariance: Learning Cardiac Dynamics via Action-Conditioned JEPAs**
  [[📝 Paper](https://arxiv.org/abs/2604.22618)] [[💻 Code](https://github.com/cljosegfer/lesaude-dynamics)]

- (*arXiv'26*) **ECG-WM: A Physiology-Informed ECG World Model for Clinical Intervention Simulation**
  [[📝 Paper](https://arxiv.org/abs/2605.17580)] [[🌐 Project](https://chenzk202212.github.io/ECG_World_Model/)]

- (*arXiv'26*) **EyeWorld: A Generative World Model of Ocular State and Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2603.14039)]

- (*CVPR'26*) **MRI Contrast Enhancement Kinetics World Model**
  [[📝 Paper](https://arxiv.org/abs/2602.19285)] [[💻 Code](https://github.com/DD0922/MRI-Contrast-Enhancement-Kinetics-World-Model)]

- (*CVPR'25*) **EchoWorld: Learning Motion-Aware World Models for Echocardiography Probe Guidance**
  [[📝 Paper](https://arxiv.org/abs/2504.13065)]

- (*arXiv'25*) **MM-DADM: Multimodal Drug-Aware Diffusion Model for Virtual Clinical Trials**
  [[📝 Paper](https://arxiv.org/abs/2502.07297)]

- (*MIDL'25*) **4D-VQ-GAN: A World Model for Synthesizing Medical Scans at Any Time Point for Personalized Disease Progression Modeling of Idiopathic Pulmonary Fibrosis**
  [[📝 Paper](https://openreview.net/forum?id=tU3IpPQCEc)] [[💻 Code](https://github.com/anzhao920/4DVQGAN)] [[📝 arXiv](https://arxiv.org/abs/2502.05713)]

- (*arXiv'24*) **Structure-aware World Model for Probe Guidance via Large-scale Self-supervised Pre-train**
  [[📝 Paper](https://arxiv.org/abs/2406.19756)]

- (*MICCAI'24*) **Cardiac Copilot: Automatic Probe Guidance for Echocardiography with World Model** (introduces Cardiac Dreamer as the world model for cardiac spatial structures)
  [[📝 Paper](https://arxiv.org/abs/2406.13165)]

### Computational Biology and Cellular Dynamics

- (*arXiv'26*) **Molecular Dynamics with Universal Hamiltonian Flow Maps Across Chemical Space**
  [[📝 Paper](https://arxiv.org/abs/2612.45361)]

- (*Nat Comput Sci'26*) **Using multi-agent reinforcement learning to infer virtual cell models representing cell dynamics and interactions with CellTRIP**
  [[📝 Paper](https://doi.org/10.1038/s43588-026-01102-w)] [[💻 Code](https://github.com/daifengwanglab/CellTRIP)] [[🌐 Weights](https://doi.org/10.5281/zenodo.23878893)]

- (*bioRxiv'26*) **Devo: A spatiotemporal world model of cell state across development and disease**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.12.13.773672v1)] [[💻 Code](https://github.com/siyuh/Devo)]

- (*arXiv'26*) **LQ-Molecule: Modeling all-atom biomolecular dynamics**
  [[📝 Paper](https://arxiv.org/abs/2612.11317)] [[💻 Code](https://github.com/LingQiong-AI-Lab/LQ-Molecule)] [[🌐 Weights](https://huggingface.co/LingQiongAILab/LQ-Molecule)]

- (*arXiv'26*) **ProtWorld: An Action-Conditioned World Model of Protein Molecular Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2612.18259)]

- (*arXiv'26*) **ReliFlow: Reliability-Calibrated Residual Transport for Combinatorial Single-Cell Perturbation Prediction**
  [[📝 Paper](https://arxiv.org/abs/2611.23999)]

- (*arXiv'26*) **LIFT: Latent Flow Matching for Probabilistic Cell Fate Dynamics with Single Cell Snapshots**
  [[📝 Paper](https://arxiv.org/abs/2611.25917)] [[💻 Code](https://github.com/van-genshin-wander/LIFT)]

- (*arXiv'26*) **MitoWorld: A Stochastic World Model of the Single-Cell Cycle under Genetic Perturbation**
  [[📝 Paper](https://arxiv.org/abs/2611.23953)]

- (*arXiv'26*) **Horizontal Flow Matching for Single-Cell Spatiotemporal Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2611.24764)]

- (*arXiv'26*) **Elysium: Simulation-Free Unbalanced Schrödinger Bridges**
  [[📝 Paper](https://arxiv.org/abs/2611.24763)]

- (*arXiv'26*) **ProTEUS: A mutation-resolved world model for closed-loop protein evolution**
  [[📝 Paper](https://arxiv.org/abs/2611.13348)] [[💻 Code](https://github.com/yikunpku/ProTEUS)]

- (*arXiv'26*) **stMIND: Learning multiscale interaction dynamics from spatial-temporal transcriptomics**
  [[📝 Paper](https://arxiv.org/abs/2611.12228)] [[💻 Code](https://github.com/LongquanLi135/stMIND)]

- (*bioRxiv'26*) **Virtual dynamics of spatiotemporal single-cell interactions**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.04.764438v1)]

- (*Protein Sci'26*) **DreamFold: A World Model to efficiently generate protein folding pathways in the latent space**
  [[📝 Paper](https://doi.org/10.1002/pro.70794)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42813590/)] [[📝 Preprint](https://www.biorxiv.org/content/10.1101/2025.03.26.645554v1)]

- (*bioRxiv'26*) **scMTG reconstructs single-cell temporal dynamics with Markov transition generators**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.06.04.730241v2)] [[💻 Code](https://github.com/liuq-lab/scMTG)]

- (*arXiv'26*) **Finsler Flow Matching: Dynamics-Aware Geodesic Interpolation for Single-Snapshot Trajectory Inference**
  [[📝 Paper](https://arxiv.org/abs/2610.11318)] [[💻 Code](https://github.com/mlbelab/FinslerFlowMatching)]

- (*arXiv'26*) **MD-LLM-2: A Transferable Language Model of Molecular Dynamics with Physical Conditioning and Explicit Path Probabilities**
  [[📝 Paper](https://arxiv.org/abs/2610.10879)]

- (*bioRxiv'26*) **Identifiable Inverse Optimal Transport for Single-Cell State Transitions**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.10.01.756056v1)] [[💻 Code](https://github.com/XTSgreen/IOT-single-cell-paper)]

- (*bioRxiv'26*) **AnnFlux: Object-Conditioned Neural Stochastic Differential Equations for Single-Cell Perturbation Dynamics**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.09.01.748703v1)]

- (*bioRxiv'26*) **MEGA-ODE: Learning Biologically Structured and Navigable Continuous Perturbation Dynamics from Sparse Omics**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.08.05.742921v1)] [[💻 Code](https://github.com/Candlelight-XYJ/MEGA-ODE)]

- (*NeurIPS'26 Workshop*) **VCLMU: Mechanism-Centric Virtual Cell World Modeling for Perturbation Response**
  [[📝 Paper](https://arxiv.org/abs/2610.04475)]

- (*arXiv'26*) **An immune world model for multiscale forecasting and therapeutic hypothesis generation**
  [[📝 Paper](https://arxiv.org/abs/2609.14709)]

- (*arXiv'26*) **CellCanon: An Agentic Cellular World Model for Prediction, Explanation, and Observation-Driven Updating**
  [[📝 Paper](https://arxiv.org/abs/2611.05890)] [[💻 Code](https://github.com/ZhaokangLiang123/CellCanon)]

- (*arXiv'26*) **MRFlow: Mechanism-Structured Residual Flow Matching for Virtual Cell Perturbation Prediction**
  [[📝 Paper](https://arxiv.org/abs/2610.13966)]

- (*Cell'26*) **RegVelo: Gene-Regulatory-Informed Dynamics of Single Cells**
  [[📝 Paper](https://doi.org/10.1016/j.cell.2026.04.022)] [[💻 Code](https://github.com/theislab/regvelo)]

- (*bioRxiv'26*) **PHAROS: Turning Single-Cell Perturbation Models into Target-Directed Drug-Combination Screens**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.09.08.749477v1)] [[💻 Code](https://github.com/jbezney61/PHAROS)]

- (*bioRxiv'26*) **Forecasting Cell State Futures from Static Snapshots**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.02.08.704720v2)] [[💻 Code](https://github.com/EperLuo/CellTempo)]

- (*Nature'26*) **An Operational Perturbation Proteomics-Based Virtual Cell Model**
  [[📝 Paper](https://doi.org/10.1038/s41586-026-11001-9)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42717098/)] [[💻 Code](https://github.com/guomics-lab/PTV-1)]

- (*bioRxiv'26*) **OPTIMIS: Optimizing Personalized Therapies through Integrated Multiscale Intelligent Simulation**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.03.24.713941v1)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41929084/)] [[💻 Code](https://github.com/wujah/OPTIMIS)]

- (*Sci Adv'25*) **Multiscale Mathematical Model-Informed Reinforcement Learning Optimizes Combination Treatment Scheduling in Glioblastoma Evolution**
  [[📝 Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13155510/)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/40779623/)] [[💻 Code](https://github.com/SunXQlab/M4RL)]

- (*bioRxiv'26*) **A Physics-Inspired Classical Digital Twin of the Cell: A Composite Multi-Clock Port-Hamiltonian Neural Network Learned from Multi-Omic Circadian Data**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.07.11.737972v3)] [[💻 Code](https://github.com/quantum-omics/Classical-Virtual-Omics)]

- (*bioRxiv'26*) **U-Pert: Unbalanced Perturbation Dynamics For Cell Fate Design**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.06.30.735555v1)]

- (*arXiv'26*) **Chreode: A Cell World Model for One-Step Temporal Dynamics and Perturbation Prediction**
  [[📝 Paper](https://arxiv.org/abs/2605.28111)] [[💻 Code](https://github.com/mufanq/Chreode)] [[🌐 Weights](https://huggingface.co/MufanQiu/chreode-pretrained)]

- (*arXiv'26*) **MolWorld: Molecule World Models for Actionable Molecular Optimization**
  [[📝 Paper](https://arxiv.org/abs/2605.08954)]

- (*arXiv'26*) **BLINK: Behavioral Latent Modeling of NK Cell Cytotoxicity**
  [[📝 Paper](https://arxiv.org/abs/2603.05110)]

- (*arXiv'26*) **Lingshu-Cell: A Generative Cellular World Model for Transcriptome Modeling Toward Virtual Cells**
  [[📝 Paper](https://arxiv.org/abs/2603.25240)]

- (*bioRxiv'26*) **Towards building a World Model to simulate perturbation-induced cellular dynamics by AlphaCell**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.03.02.709176v1)]

- (*arXiv'25*) **VCWorld: A Biological World Model for Virtual Cell Simulation**
  [[📝 Paper](https://arxiv.org/abs/2512.00306)]

### Longitudinal EHR and Clinical Trajectories

- (*ICLR'27*) **MedRoAM: Improving Rollout Robustness and Intervention Sensitivity in Medical Language World Models**
  [[📝 Paper](https://arxiv.org/abs/2612.34548)]

- (*arXiv'26*) **GP-JEPA: Learning Distributional World Models under Partial Observability with Gaussian Processes**
  [[📝 Paper](https://arxiv.org/abs/2612.36031)]

- (*medRxiv'26*) **HealthFound: a health world model for quantitative reasoning on longitudinal health profiles**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.10.03.26364142v3.full)]

- (*arXiv'26*) **Continual World Models with Historical Distribution Regularization**
  [[📝 Paper](https://arxiv.org/abs/2612.11736)]

- (*arXiv'26*) **When Can Patient Models Support Virtual Control Arms? A World Model and a Clinical Language Model on 72 Oncology Trials**
  [[📝 Paper](https://arxiv.org/abs/2612.22219)]

- (*arXiv'26*) **Simulating Patient Trajectories at Health-System Scale with a Generative EHR Foundation Model**
  [[📝 Paper](https://arxiv.org/abs/2612.19656)] [[💻 Code](https://github.com/ipolharvard/ethos-ares)]

- (*NeurIPS'26*) **Competing Event World Models: Autoregressive Generation Under Interventions on When and What to Do**
  [[📝 Paper](https://arxiv.org/abs/2612.04199)] [[🌐 Project](https://github.com/rajesh-lab/competing-event-models)]

- (*arXiv'26*) **Simulating the Patient, Not Just the Population: Aligning Autoregressive Patient Simulators for Clinical Faithfulness**
  [[📝 Paper](https://arxiv.org/abs/2612.09457)] [[💻 Code](https://github.com/jameszhou-gl/CLiPS)]

- (*arXiv'26*) **HiSAR: Hierarchical Patient State-Action Representations for Efficient EHR World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2612.09456)] [[💻 Code](https://github.com/jameszhou-gl/HiSAR)]

- (*arXiv'26*) **ETHOS-flex: Autoregressive Generation of Irregular, Mixed-Type Clinical Event Sequences**
  [[📝 Paper](https://arxiv.org/abs/2612.05255)]

- (*Findings of EMNLP'26*) **MedACE: A Time-Aware Asynchronous Clinical Environment for Long-Horizon Medical Treatment Decision-Making**
  [[📝 Paper](https://aclanthology.org/2026.findings-emnlp.2316/)] [[📝 DOI](https://doi.org/10.18653/2026.findings-emnlp.2316)]

- (*arXiv'26*) **Poetics: A Unified Training Framework for Generative Patient Models**
  [[📝 Paper](https://arxiv.org/abs/2612.01795)]

- (*arXiv'26*) **PedsFM: Learning Pediatric Trajectories at Native Physiological Resolution with a Hybrid Discrete-Continuous Architecture**
  [[📝 Paper](https://arxiv.org/abs/2611.40221)]

- (*bioRxiv'26*) **Forecasting Human Sleep Dynamics with a Latent-State Framework**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.23.768504v1)]

- (*IEEE TBME'26*) **InterGenEHR+: An Interactive Framework for Natural Language-Conditioned Generation of Longitudinal Patient Trajectories**
  [[📝 Paper](https://arxiv.org/abs/2611.33788)] [[🌐 Project](https://panxulab.github.io/InterGenEHR/)]

- (*arXiv'26*) **TWICE: Toward a digital twin of ICU patients with a generative event model for forecasting trajectories and simulating treatment response**
  [[📝 Paper](https://arxiv.org/abs/2611.27028)]

- (*arXiv'26*) **A world model for longitudinal health-trajectory prediction in older adults across multinational cohorts**
  [[📝 Paper](https://arxiv.org/abs/2611.28175)] [[💻 Code](https://github.com/wujingyipku/Health-World-Model)]

- (*arXiv'26*) **OICycle: Observe, Infer, and Intervene Cycle for Belief-State Learning in Longitudinal Clinical Decision Making**
  [[📝 Paper](https://arxiv.org/abs/2611.22826)]

- (*arXiv'26*) **NOAH: Learning the Full Patient Journey. A Longitudinal Multimodal Time-Aware Model for Representation and Forecasting**
  [[📝 Paper](https://arxiv.org/abs/2609.09140)] [[🌐 Project](https://tsusetzky.github.io/noah/)]

- (*arXiv'26*) **Learning Continuous Patient Trajectories from Electronic Health Records**
  [[📝 Paper](https://arxiv.org/abs/2609.36144)]

- (*arXiv'26*) **Intervention-Conditioned Counterfactual Human Digital Twin Generator**
  [[📝 Paper](https://arxiv.org/abs/2610.40664)]

- (*arXiv'26*) **Curiosity-0826-4B: Generative Medical Event Sequence Modeling Across Pediatric and Adult Populations**
  [[📝 Paper](https://arxiv.org/abs/2611.15710)]

- (*arXiv'26*) **ICare-DT: a digital twin for continuous forecasting of intensive care patients**
  [[📝 Paper](https://arxiv.org/abs/2611.09712)]

- (*arXiv'26*) **When to Trust Simulated Patient Responses: Support-Gated World Models for Vasopressor Decision Support**
  [[📝 Paper](https://arxiv.org/abs/2611.18458)]

- (*arXiv'26*) **Learning response-aware patient dynamics for respiratory support**
  [[📝 Paper](https://arxiv.org/abs/2609.32782)]

- (*arXiv'26*) **Learning a patient world model for health system simulation in intensive care**
  [[📝 Paper](https://arxiv.org/abs/2611.08392)]

- (*arXiv'26*) **Forecasting Patient Trajectories from the Electronic Health Records with Action-Conditioned World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.23862)]

- (*arXiv'26*) **PulmoWorld: An Asynchronous Multimodal Medical World Model for Longitudinal Pneumonia Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2610.38289)]

- (*medRxiv'26*) **Digital Twin Workflow for Continuous Glucose Forecasting: Real-Time Data Assimilation Using Reinforcement Learning**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.10.23.26366163v1)]

- (*arXiv'26*) **Saga: an in silico ontology for a multimodal patient world model**
  [[📝 Paper](https://arxiv.org/abs/2610.33054)]

- (*medRxiv'26*) **FERMAT: An Autoregressive Clinical Foundation Model for Disease Risk and Clinical Event Prediction**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.10.11.26365210v1)]

- (*arXiv'26*) **PatientWM: Towards Generalizable Clinical World Models via Unified Patient States**
  [[📝 Paper](https://arxiv.org/abs/2610.17059)]

- (*arXiv'26*) **Sign-Constrained Intervention Effects for Domain-Generalizable ICU World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.11090)]

- (*arXiv'26*) **Similar Predictive Fit but Different Latent Dynamics: Characterizing Learned Dynamical Structure in Personalized Models of Brain Disorders**
  [[📝 Paper](https://arxiv.org/abs/2610.10850)]

- (*arXiv'26*) **HyperNSDE: Personalized Neural SDEs for Joint Static-Longitudinal Clinical Data Generation**
  [[📝 Paper](https://arxiv.org/abs/2610.07383)] [[💻 Code](https://github.com/perrinechassat/HyperNSDE)]

- (*npj Metab Health Dis'26*) **A Digital Twin for Tracking and Forecasting Glycemia with Septic Patients in ICUs**
  [[📝 Paper](https://doi.org/10.1038/s44324-026-00132-2)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42823439/)]

- (*medRxiv'26*) **A World Model Simulates the Latent Dynamics of Human Health**
  [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.09.19.26363460v1)]

- (*Front Med'26*) **Beyond Static Risk Scores: Dynamic World Models Simulating Patient-Specific Trajectories to Inform Preoperative Risk Mitigation Strategies**
  [[📝 Paper](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1913206/full)]

- (*arXiv'26*) **FlatASCEND: Autoregressive Clinical Sequence Generation with Continuous Time Prediction and Association-Based Pharmacological Testing**
  [[📝 Paper](https://arxiv.org/abs/2605.04071)]

- (*arXiv'26*) **High-Fidelity Longitudinal Patient Simulation Using Real-World Data**
  [[📝 Paper](https://arxiv.org/abs/2601.17310)] [[💻 Code](https://github.com/yuakagi/Watcher)]

- (*arXiv'26*) **Intervention-Aware Clinical World Model for Post-Op Outcome Forecasting in Cardiology**
  [[📝 Paper](https://arxiv.org/abs/2608.13518)] [[💻 Code](https://github.com/cys1102/af-blanking-world-model)]

- (*arXiv'26*) **EHR-MPC: Inference-Time Control for Sepsis Treatment with Generative Patient Digital Twins**
  [[📝 Paper](https://arxiv.org/abs/2607.08793)]

- (*arXiv'26*) **OphthaDT: Generative Digital Twins for Forecasting Visual Acuity Trajectories in Ophthalmology**
  [[📝 Paper](https://arxiv.org/abs/2606.22101)]

- (*arXiv'26*) **Neural Operator-Based Digital Twins for Modeling Amyloid-Beta and Tau Propagation and Treatment Optimization in Alzheimer's Disease**
  [[📝 Paper](https://arxiv.org/abs/2606.25185)]

- (*arXiv'26*) **Transition-Based Digital Twin Modelling for Alzheimer's Disease under Sparse Longitudinal Data**
  [[📝 Paper](https://arxiv.org/abs/2606.09671)]

- (*arXiv'26*) **ChronoMedicalWorld: A Medical World Model for Learning Patient Trajectories from Longitudinal Care Data**
  [[📝 Paper](https://arxiv.org/abs/2605.21963)]

- (*arXiv'26*) **Toward World Modeling of Physiological Signals with Chaos-Theoretic Balancing and Latent Dynamics (NormWear-2)**
  [[📝 Paper](https://arxiv.org/abs/2605.15465)]

- (*arXiv'26*) **Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model**
  [[📝 Paper](https://arxiv.org/abs/2605.14723)] [[💻 Code](https://github.com/FreedomIntelligence/SepsisAgent)]

- (*arXiv'26*) **Simulating Clinical Interventions with a Generative Multimodal Model of Human Physiology (HealthFormer)**
  [[📝 Paper](https://arxiv.org/abs/2604.27899)]

- (*arXiv'26*) **EHRWorld: A Patient-Centric Medical World Model for Long-Horizon Clinical Trajectories**
  [[📝 Paper](https://arxiv.org/abs/2602.03569)]

- (*arXiv'26*) **Generating Counterfactual Patient Timelines from Real-World Data**
  [[📝 Paper](https://arxiv.org/abs/2604.02337)]

- (*arXiv'26*) **RAVEN: Scaling Recurrence-Aware Foundation Models for Clinical Records via Next-Visit Prediction**
  [[📝 Paper](https://arxiv.org/abs/2603.24562)]

- (*NPJ Digit Med'25*) **Large Language Models Forecast Patient Health Trajectories Enabling Digital Twins**
  [[📝 Paper](https://doi.org/10.1038/s41746-025-02004-3)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41034564/)] [[💻 Code](https://github.com/MendenLab/DT-GPT)]

- (*arXiv'25*) **medDreamer: Model-Based Reinforcement Learning with Latent Imagination on Complex EHRs for Clinical Decision Support**
  [[📝 Paper](https://arxiv.org/abs/2505.19785)]

- (*arXiv'25*) **Generative Medical Event Models Improve with Scale (CoMET)**
  [[📝 Paper](https://arxiv.org/abs/2508.12104)]

### Treatment Planning and Clinical Decision Support

- (*arXiv'26*) **MedDriftWM: One-Step Medical World Models via Multi-Positive Drifting for Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2612.33778)]

- (*arXiv'26*) **SuperDose: Sample-Efficient Treatment Learning Inside a Neural World Model for Mechanistic Physiological Models**
  [[📝 Paper](https://arxiv.org/abs/2612.27897)]

- (*arXiv'26*) **When Can Patient Models Support Virtual Control Arms? A World Model and a Clinical Language Model on 72 Oncology Trials**
  [[📝 Paper](https://arxiv.org/abs/2612.22219)]

- (*Findings of EMNLP'26*) **MedACE: A Time-Aware Asynchronous Clinical Environment for Long-Horizon Medical Treatment Decision-Making**
  [[📝 Paper](https://aclanthology.org/2026.findings-emnlp.2316/)] [[📝 DOI](https://doi.org/10.18653/2026.findings-emnlp.2316)]

- (*arXiv'26*) **TWICE: Toward a digital twin of ICU patients with a generative event model for forecasting trajectories and simulating treatment response**
  [[📝 Paper](https://arxiv.org/abs/2611.27028)]

- (*arXiv'26*) **A world model for longitudinal health-trajectory prediction in older adults across multinational cohorts**
  [[📝 Paper](https://arxiv.org/abs/2611.28175)] [[💻 Code](https://github.com/wujingyipku/Health-World-Model)]

- (*bioRxiv'26*) **Biologically Guided Deep Learning for Personalized PSA Forecasting in Intermittent Prostate Cancer Therapy**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.11.19.767900v1)]

- (*Findings of EMNLP'26*) **EpiWorld: Grounding LLM Policy Agents in Epidemiological World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.02744)]

- (*arXiv'26*) **An immune world model for multiscale forecasting and therapeutic hypothesis generation**
  [[📝 Paper](https://arxiv.org/abs/2609.14709)]

- (*arXiv'26*) **Personalized health coaching via coachable health age and counterfactual wearable trajectories**
  [[📝 Paper](https://arxiv.org/abs/2611.08568)]

- (*arXiv'26*) **PulmoWorld: An Asynchronous Multimodal Medical World Model for Longitudinal Pneumonia Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2610.38289)]

- (*arXiv'26*) **CaMeWM: A Causal Medical World Model for Generative Tumor Evolution and Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2610.26923)]

- (*arXiv'26*) **APOD: Reasoning-Guided Agentic Population Ordinary Differential Equation Discovery for Pharmacological Digital Twins**
  [[📝 Paper](https://arxiv.org/abs/2610.06227)] [[💻 Code](https://gitlab.inria.fr/compo/apod)]

- (*arXiv'26*) **Graph World Models for Constrained Epidemic Policy Planning**
  [[📝 Paper](https://arxiv.org/abs/2609.35545)] [[💻 Code](https://anonymous.4open.science/r/epimind-9706/README.md)]

- (*arXiv'26*) **An Uncertainty-Guided Digital Twin Framework for Online Adaptive Proton Therapy in Head and Neck Cancer: A Feasibility Study**
  [[📝 Paper](https://arxiv.org/abs/2609.39010)]

- (*Front Med'26*) **Beyond Static Risk Scores: Dynamic World Models Simulating Patient-Specific Trajectories to Inform Preoperative Risk Mitigation Strategies**
  [[📝 Paper](https://www.frontiersin.org/journals/medicine/articles/10.3389/fmed.2026.1913206/full)]

- (*ECCV'26*) **CLARITY: Medical World Model for Guiding Treatment Decisions by Modeling Context-Aware Disease Trajectories in Latent Space**
  [[📝 Paper](https://arxiv.org/abs/2512.08029)] [[💻 Code](https://github.com/DingTianxingjian/CLARITY)] [[🌐 Project](https://dingtianxingjian.github.io/clarity-project-page/)]

- (*Life AI'26*) **Diffusion-Pref: Diffusion World Model Guided Zero-Shot Preference Learning for Safe Glucose Control in Type 1 Diabetes**
  [[📝 Paper](https://www.sciltp.com/journals/lifeai/articles/2604003779)] [[💻 Code](https://github.com/aussie-bzhang/Diffusion-Pref)]

- (*npj Syst Biol Appl'26*) **Learning Patient-Specific Spatial Biomarker Dynamics via Operator Learning for Alzheimer's Disease Progression**
  [[📝 Paper](https://doi.org/10.1038/s41540-026-00719-x)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42082519/)]

- (*AISTATS'26*) **Bayesian Inverse Transition Learning: Learning Dynamics from Near-Optimal Trajectories**
  [[📝 Paper](https://proceedings.mlr.press/v300/benac26a.html)]

- (*bioRxiv'26*) **OPTIMIS: Optimizing Personalized Therapies through Integrated Multiscale Intelligent Simulation**
  [[📝 Paper](https://www.biorxiv.org/content/10.64898/2026.03.24.713941v1)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41929084/)] [[💻 Code](https://github.com/wujah/OPTIMIS)]

- (*AAAI'26*) **Bootstrapping Personalized Insulin Therapy via Model-Based Reinforcement Learning: An In Silico Study**
  [[📝 Paper](https://ojs.aaai.org/index.php/AAAI/article/view/41160)]

- (*J Neuroeng Rehabil'25*) **Towards AI-Based Precision Rehabilitation via Contextual Model-Based Reinforcement Learning**
  [[📝 Paper](https://doi.org/10.1186/s12984-025-01771-0)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/41419889/)]

- (*Sci Adv'25*) **Multiscale Mathematical Model-Informed Reinforcement Learning Optimizes Combination Treatment Scheduling in Glioblastoma Evolution**
  [[📝 Paper](https://pmc.ncbi.nlm.nih.gov/articles/PMC13155510/)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/40779623/)] [[💻 Code](https://github.com/SunXQlab/M4RL)]

- (*npj Digit Med'25*) **Digital Twin Brain Simulator for Real-Time Consciousness Monitoring and Virtual Intervention Using Primate Electrocorticogram Data**
  [[📝 Paper](https://doi.org/10.1038/s41746-025-01444-1)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/39929926/)]

- (*arXiv'26*) **Intervention-Aware Clinical World Model for Post-Op Outcome Forecasting in Cardiology**
  [[📝 Paper](https://arxiv.org/abs/2608.13518)] [[💻 Code](https://github.com/cys1102/af-blanking-world-model)]

- (*arXiv'26*) **Optimal Stimulation Sites Are Not the Most Affected: Personalised Models of Resting-State fMRI in Alzheimer's Disease**
  [[📝 Paper](https://arxiv.org/abs/2607.24356)] [[💻 Code](https://github.com/cristianocapone/AD-reservoir-FC-stimulation)]

- (*MICCAI'26 Workshop*) **Automatic Patient-Specific Microwave Ablation Planning Accelerated by a Physics-Guided Deep Learning Model**
  [[📝 Paper](https://arxiv.org/abs/2608.03086)]

- (*MICCAI'26 Workshop*) **Anticipatory Digital Twins for Online Head-and-Neck Adaptive Proton Therapy via Foundation-Model Registration**
  [[📝 Paper](https://arxiv.org/abs/2608.00831)]

- (*arXiv'26*) **A Digital-Twin Framework for Forecasting Treatment-Day Imaging with Contour Uncertainty in Adaptive Proton Radiotherapy**
  [[📝 Paper](https://arxiv.org/abs/2609.24725)]

- (*arXiv'26*) **A Diffusion-Model Subpopulation Digital Twin for Mobile Health Deployment: A Case Study on the HeartSteps Intervention**
  [[📝 Paper](https://arxiv.org/abs/2607.21403)]

- (*arXiv'26*) **Enhancing Personalized Bladder Cancer Treatment Through Reinforcement Learning: A Recurrent Patient State Transition Decision Support Framework**
  [[📝 Paper](https://arxiv.org/abs/2607.16916)]

- (*arXiv'26*) **AI-Augmented Adaptive Digital Twin Modeling for Brain Tumor Evolution Prediction and Treatment Scheduling**
  [[📝 Paper](https://arxiv.org/abs/2607.13877)]

- (*arXiv'26*) **EHR-MPC: Inference-Time Control for Sepsis Treatment with Generative Patient Digital Twins**
  [[📝 Paper](https://arxiv.org/abs/2607.08793)]

- (*Phys Med Biol'26*) **A Digital Twin Framework for Adaptive Treatment Planning in Radiotherapy**
  [[📝 Paper](https://doi.org/10.1088/1361-6560/ae835a)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42361838/)]

- (*arXiv'26*) **Neural Operator-Based Digital Twins for Modeling Amyloid-Beta and Tau Propagation and Treatment Optimization in Alzheimer's Disease**
  [[📝 Paper](https://arxiv.org/abs/2606.25185)]

- (*arXiv'26*) **Treatment Response Optimized Clinical Decision Support AI System via Digital Twin Simulation**
  [[📝 Paper](https://arxiv.org/abs/2606.17405)]

- (*arXiv'26*) **Data-Driven Modeling and Predictive Control of Chronic Diseases: An Ulcerative Colitis Application**
  [[📝 Paper](https://arxiv.org/abs/2610.04242)]

- (*Comput Biol Med'26*) **Causal Counterfactual Simulation for Treatment Decisions in Multimodal Lung Disease Data**
  [[📝 Paper](https://doi.org/10.1016/j.compbiomed.2026.111807)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42275812/)]

- (*IEEE JBHI'26*) **TwinRL-Onco: A World Model-Empowered Digital Twin Framework with Hierarchical Reinforcement Learning for Venetoclax Resistance Trajectory Prediction and Adaptive Therapy Optimization in Chronic Lymphocytic Leukemia**
  [[📝 Paper](https://doi.org/10.1109/JBHI.2026.3696685)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42184194/)]

- (*arXiv'26*) **Agentifying Patient Dynamics within LLMs through Interacting with Clinical World Model**
  [[📝 Paper](https://arxiv.org/abs/2605.14723)] [[💻 Code](https://github.com/FreedomIntelligence/SepsisAgent)]

- (*arXiv'26*) **ECG-WM: A Physiology-Informed ECG World Model for Clinical Intervention Simulation**
  [[📝 Paper](https://arxiv.org/abs/2605.17580)] [[🌐 Project](https://chenzk202212.github.io/ECG_World_Model/)]

- (*arXiv'26*) **Policy4OOD: A Knowledge-Guided World Model for Policy Intervention Simulation against the Opioid Overdose Crisis**
  [[📝 Paper](https://arxiv.org/abs/2602.12373)]

- (*arXiv'26*) **Brain-WM: Brain Glioblastoma World Model**
  [[📝 Paper](https://arxiv.org/abs/2603.07562)] [[💻 Code](https://github.com/thibault-wch/Brain-GBM-world-model)]

- (*arXiv'25*) **MM-DADM: Multimodal Drug-Aware Diffusion Model for Virtual Clinical Trials**
  [[📝 Paper](https://arxiv.org/abs/2502.07297)]

- (*ICCV'25*) **Medical World Model: Generative Simulation of Tumor Evolution for Treatment Planning**
  [[📝 Paper](https://arxiv.org/abs/2506.02327)] [[💻 Code](https://github.com/scott-yjyang/MeWM)] [[🌐 Project](https://yijun-yang.github.io/MeWM/)]

- (*AI Medicine'26*) **World Model Enhanced Offline Reinforcement Learning for Sequential Intervention Optimization in Acute Kidney Injury**
  [[📝 Paper](https://www.sciltp.com/journals/aim/articles/2602002965)]

- (*arXiv'25*) **Evolving Diagnostic Agents in a Virtual Clinical Environment**
  [[📝 Paper](https://arxiv.org/abs/2510.24654)]

### Surgical Simulation and Embodied Healthcare

- (*arXiv'26*) **DCC-WM: Demasking Causal Construction for Image-Guided Action Planning in Medical Robotics**
  [[📝 Paper](https://arxiv.org/abs/2612.38998)]

- (*arXiv'26*) **From Actions to Reactions: Learning Instrument-Conditioned Tissue Geometry for Surgical World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2611.39936)] [[🌐 Project](https://GenerativeIntelligence-HITSZ.github.io/SurgReact/)]

- (*arXiv'26*) **ColonoWorld: Camera-Controlled Full-Procedure Colonoscopy Video Generation**
  [[📝 Paper](https://arxiv.org/abs/2611.30372)] [[💻 Code](https://github.com/AIDASLab/ColonoWorld)] [[🌐 Project](https://aidaslab.github.io/ColonoWorld/)]

- (*arXiv'26*) **SonoAtlasWorld: Anatomy-Grounded Ultrasound World Models for Wide-Range Scanning**
  [[📝 Paper](https://arxiv.org/abs/2611.26867)] [[🌐 Project](https://sonoatlasworld.github.io/SonoAtlasWorld/)]

- (*arXiv'26*) **SurgGenesis: A Generative Surgical World Model for Future-Aware Surgical Understanding**
  [[📝 Paper](https://arxiv.org/abs/2611.32054)] [[💻 Code](https://github.com/Zh-Qr/SurgGenesis)] [[🌐 Project](https://zh-qr.github.io/SurgGenesis/)]

- (*arXiv'26*) **KineState-SWAM: A Surgical World Action Model with Explicit Kinematics and Causal Interaction Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2611.28871)]

- (*arXiv'26*) **Feature-Space Latent Forecasting for Endoscopic Surgical Video Understanding**
  [[📝 Paper](https://arxiv.org/abs/2611.18750)]

- (*arXiv'26*) **SurgCast: Action-Conditioned Future Skeletons for Controllable Surgical World Models**
  [[📝 Paper](https://arxiv.org/abs/2610.15645)] [[🌐 Project](https://surgcast.netlify.app/)]

- (*arXiv'26*) **SurgTransfer: Multi-Step Latent Action Modeling for Action Transfer in Surgical World Model**
  [[📝 Paper](https://arxiv.org/abs/2611.05443)] [[💻 Code](https://github.com/bhattarailab/Surgical-Vision-World-Model)]

- (*arXiv'26*) **SurgGMF: Fully Causal Gaussian Motion Forecasting for Anticipatory Surgical Scene Rendering**
  [[📝 Paper](https://arxiv.org/abs/2609.34733)]

- (*arXiv'26*) **Towards Surgical World-Action Modeling: A Preliminary Joint Visual-Trajectory Forecasting for Surgical Motion Planning**
  [[📝 Paper](https://arxiv.org/abs/2608.20284)]

- (*arXiv'26*) **NVIDIA Cosmos-H-Dreams: Real-Time Generative Physics Simulation for Surgical Robotics**
  [[📝 Paper](https://arxiv.org/abs/2608.24199)] [[💻 Code](https://github.com/isaac-for-healthcare/Cosmos-H-Dreams)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Dreams)]

- (*arXiv'26*) **Progressive Experience Fusion for Multi-Task World Model Control in Endovascular Navigation**
  [[📝 Paper](https://arxiv.org/abs/2608.18647)]

- (*arXiv'26*) **Surgical WAM: A World-Action Model for Data-Efficient Surgical Robot Learning**
  [[📝 Paper](https://arxiv.org/abs/2608.11204)]

- (*arXiv'26*) **Stable Long-Horizon Neural ODE Reduced-Order Models via Learned Feedback for Biological Growth and Remodeling**
  [[📝 Paper](https://arxiv.org/abs/2604.13820)] [[💻 Code](https://github.com/joel-laudo/TE-skin-NODE-ROM)]

- (*Nat Mach Intell'25*) **Model-Based Reinforcement Learning for Ultrasound-Driven Autonomous Microrobots**
  [[📝 Paper](https://doi.org/10.1038/s42256-025-01054-2)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/40709099/)] [[💻 Code](https://github.com/M-Medany/Model-Based-Reinforcement-Learning-for-Ultrasound-Driven-Autonomous-Microrobots)]

- (*arXiv'26*) **S2-HWM: Sparse Event-Structured Hierarchical World Model for Long-Horizon Surgical Robot Manipulation**
  [[📝 Paper](https://arxiv.org/abs/2608.13103)]

- (*arXiv'26*) **CrossScope: A Role-Asymmetric World Model for Joint Dual-Scope Surgical Video Prediction**
  [[📝 Paper](https://arxiv.org/abs/2608.03211)]

- (*arXiv'26*) **EndoWAM: A Grounded World-Action Model for Generalizable Endoscopic Navigation**
  [[📝 Paper](https://arxiv.org/abs/2608.01221)]

- (*arXiv'26*) **Failure Detection for Surgical Robot Imitation Policies via Flow-Matching World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2607.27511)]

- (*arXiv'26*) **SurgVista: Long-Horizon Surgical World Modeling with Plausible Instrument-Tissue Dynamics**
  [[📝 Paper](https://arxiv.org/abs/2606.19889)]

- (*arXiv'26*) **Toward Safe Autonomous Robotic Endovascular Interventions using World Models**
  [[📝 Paper](https://arxiv.org/abs/2604.20151)]

- (*arXiv'26*) **SAW: Toward a Surgical Action World Model via Controllable and Scalable Video Generation**
  [[📝 Paper](https://arxiv.org/abs/2603.13024)]

- (*ICLR'26 Rejected*) **Unified Surgical World Model for Structured Understanding, Long-Horizon Prediction, and Fine-Grained Generation**
  [[📝 Paper](https://openreview.net/forum?id=Kk9t5empEf)]

- (*MIDL'26 rejected*) **Learning Action-Conditioned World Models for Cataract Surgery from Unlabeled Videos (SurgWorld)**
  [[📝 Paper](https://openreview.net/forum?id=aYQYOVm2AB)]

- (*arXiv'26*) **Open-H-Embodiment: A Large-Scale Dataset for Enabling Foundation Models in Medical Robotics**
  [[📝 Paper](https://arxiv.org/abs/2604.21017)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Surgical-Simulator)] [[💻 Code](https://github.com/NVIDIA-Medtech/Cosmos-H-Surgical-Simulator)] [[🌐 Project](https://open-h.github.io/open-h-embodiment/)]

- (*arXiv'25*) **Cosmos-H-Surgical: Learning Surgical Robot Policies from Videos via World Modeling**
  [[📝 Paper](https://arxiv.org/abs/2512.23162)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Surgical-Simulator)] [[💻 Code](https://github.com/nvidia-cosmos/cosmos-cookbook)]

- (*arXiv'25*) **Cosmos-Surg-dVRK: World Foundation Model-based Automated Online Evaluation of Surgical Robot Policy Learning**
  [[📝 Paper](https://arxiv.org/abs/2510.16240)]

- (*MICCAI'25*) **World Model for AI Autonomous Navigation in Mechanical Thrombectomy**
  [[📝 Paper](https://arxiv.org/abs/2509.25518)]

- (*arXiv'25*) **Visuomotor Grasping with World Models for Surgical Robots**
  [[📝 Paper](https://arxiv.org/abs/2508.11200)]

- (*arXiv'25*) **Towards Suturing World Models: Learning Predictive Models for Robotic Surgical Tasks**
  [[📝 Paper](https://arxiv.org/abs/2503.12531)] [[🌐 Project](https://mkturkcan.github.io/suturingmodels/)]

- (*MICCAI Workshop'25*) **Surgical Vision World Model**
  [[📝 Paper](https://arxiv.org/abs/2503.02904)] [[💻 Code](https://github.com/bhattarailab/Surgical-Vision-World-Model)]

- (*arXiv'24*) **World Models for General Surgical Grasping**
  [[📝 Paper](https://arxiv.org/abs/2405.17940)]

---

<a id="resources"></a>

<a id="-datasets-benchmarks-and-simulators"></a>

## 🧰 Resources

> For datasets, benchmarks and simulators, this index is narrower than a general medical AI directory. Datasets must support at least one qualifying medical world model, benchmarks must evaluate dynamics or rollouts, and simulators must expose an implementation that advances a medical state. Inclusion here does not place a dataset-only or benchmark-only paper in the main paper list.

### Datasets

| Resource | Domain | World-model use | Access |
|---|---|---|---|
| **Open-H-Embodiment** | Surgical robotics | Synchronized video and robot kinematics across multiple clinical platforms for training action-conditioned surgical rollouts. | [[📦 Dataset](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Open-H-Embodiment)] [[🌐 Project](https://open-h.github.io/open-h-embodiment/)] [[📝 Paper](https://arxiv.org/abs/2604.21017)] |
| **MIMIC-IV** | Longitudinal EHR | Timestamped hospital and ICU trajectories used for treatment-conditioned patient simulation, including the SepsisAgent clinical world model. | [[📦 Dataset](https://physionet.org/content/mimiciv/3.0/)] [[📝 Example](https://arxiv.org/abs/2605.14723)] |
| **MIMIC-IV-ECG** | Cardiac electrophysiology | ECGs linked to clinical records for learning event-conditioned cardiac state transitions. | [[📦 Dataset](https://physionet.org/content/mimic-iv-ecg/1.0/)] [[📝 Example](https://arxiv.org/abs/2604.22618)] |
| **ISLES 2017** | Cerebral perfusion MRI | Perfusion-weighted time series and reference maps used by the HemoPIC cerebral hemodynamics digital twin. | [[📦 Dataset](https://zenodo.org/records/17736412)] [[💻 HemoPIC](https://github.com/jhuldr/HemoPIC)] |

### Benchmarks

| Benchmark | Domain | What it evaluates | Availability |
|---|---|---|---|
| **ivbench** | Clinical trial simulation | Scores patient world models on 9,996 audited within-trial contrasts from 7,207 registered trials using an intervention-blind reference, measuring how much accuracy depends on knowing the tested intervention. | [[📝 Paper](https://arxiv.org/abs/2611.05907)] [[💻 Code and data](https://github.com/alicemkyn/ivbench)] |
| **T1D Digital Twin Decision-Quality Benchmark** | Glucose-insulin dynamics | Fits each twin under one basal-bolus regimen and evaluates glucose-trajectory fidelity, treatment-ranking correlation and decision regret under 20 alternative regimens in 30 UVA/Padova virtual patients; entirely in silico. | [[📝 Paper](https://arxiv.org/abs/2610.30577)] [[💻 Code and protocol](https://github.com/Veeeeeee7/T1D-Digital-Twin-Benchmark)] |
| **SurgWMBench** | Surgical instrument motion | Short-horizon trajectory prediction, recursive rollout stability, and perturbation robustness on SAR-RARP50 suturing clips; distinguishes image-conditioned from fully predictive rollout settings. | [[📝 Paper specification](https://arxiv.org/abs/2608.08070)] `Paper only` |
| **Open-H Multi-Embodiment Surgical Benchmark** | Surgical robotics | Action-conditioned future-video fidelity across nine robot embodiments using frame decay, tool consistency, and tool displacement metrics. | [[📦 Data](https://huggingface.co/datasets/nvidia/PhysicalAI-Robotics-Open-H-Embodiment)] [[💻 Evaluation](https://github.com/NVIDIA-Medtech/Cosmos-H-Surgical-Simulator)] |
| **UniSWM-Bench** | Surgical workflow and video | Five understanding tasks, two long-horizon prediction tasks, and three action- or movement-conditioned generation tasks. | [[📝 Paper specification](https://openreview.net/forum?id=Kk9t5empEf)] `Paper only` |
| **SAFE** | Surgical video world models | Tests whether action-conditioned surgical video models follow edited robot commands from a fixed first frame, combining same-frame command interventions, tool and tissue tracking, and blinded clinical review across five Open-H datasets. | [[📝 Paper](https://arxiv.org/abs/2612.25474)] `Paper only` |
| **SurgVeo and Surgical Plausibility Pyramid** | Surgical video | Expert assessment of generated rollouts at 1, 3, and 8 seconds across visual, instrument-operation, environment-feedback, and surgical-intent plausibility. | [[📝 Paper and protocol](https://arxiv.org/abs/2511.01775)] `Paper only` |

### Simulators

| Simulator | Medical state | Rollout interface | Access |
|---|---|---|---|
| **OSS-DBS v2** | Brain electric field and stimulated neural pathways | Computes stimulation-dependent fields and neural responses from electrode and tissue models; a biophysical planning aid, not a validated clinical-outcome simulator. | [[💻 Code](https://github.com/SFB-ELAINE/OSS-DBSv2)] [[📝 Paper](https://www.medrxiv.org/content/10.64898/2026.10.10.26365197v1)] |
| **Cosmos-H-Dreams** | Surgical video and robot state | Streams action-conditioned video chunks and returns generated observations to a robot policy for interactive closed-loop rollouts; released with serving code and model weights. | [[💻 Code](https://github.com/isaac-for-healthcare/Cosmos-H-Dreams)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Dreams)] [[📝 Paper](https://arxiv.org/abs/2608.24199)] |
| **Lung CT Monte Carlo Workflow** | Light transport in patient-specific thoracic tissues | Propagates photons through CT-derived lung anatomy to simulate 3D fluence under alternative illumination and tissue conditions; dosimetry only, not longitudinal disease or treatment-response prediction. | [[💻 Code](https://github.com/JohanDiazTovar/Monte-Carlo-Modeling-of-Light-Propagation-in-Healthy-and-Diseased-Human-Lungs)] [[📝 Paper](https://doi.org/10.1073/pnas.2612370123)] [[📝 PubMed](https://pubmed.ncbi.nlm.nih.gov/42574619/)] |
| **Cosmos-H-Surgical-Simulator** | Surgical scene and robot state | Generates future surgical video from an initial frame and robot-kinematic action sequence across multiple embodiments. | [[💻 Code](https://github.com/NVIDIA-Medtech/Cosmos-H-Surgical-Simulator)] [[🌐 Weights](https://huggingface.co/nvidia/Cosmos-H-Surgical-Simulator)] |
| **HemoPIC** | Cerebral hemodynamics | Fits patient-specific tracer transport and rolls perfusion dynamics through a physics-informed digital twin; includes a runnable demo. | [[💻 Code and demo](https://github.com/jhuldr/HemoPIC)] [[📝 Paper](https://arxiv.org/abs/2607.08799)] |
| **MeWM** | Liver tumor state | Synthesizes treatment-conditioned post-intervention tumor states for TACE planning and survival analysis. | [[💻 Code](https://github.com/scott-yjyang/MeWM)] [[🌐 Project](https://yijun-yang.github.io/MeWM/)] |
| **SepsisAgent Clinical World Model** | ICU patient state | Simulates counterfactual patient trajectories under candidate fluid and vasopressor interventions. | [[💻 Code](https://github.com/FreedomIntelligence/SepsisAgent)] [[📝 Paper](https://arxiv.org/abs/2605.14723)] |
| **Brain-WM** | Glioblastoma and longitudinal MRI | Couples treatment planning with treatment-conditioned future MRI generation for disease-progression simulation. | [[💻 Code](https://github.com/thibault-wch/Brain-GBM-world-model)] [[📝 Paper](https://arxiv.org/abs/2603.07562)] |

### 🔗 Related Repositories

- **Awesome-Self-Evolving-AI-for-Agentic-Healthcare**
  [[💻 Repository](https://github.com/ZhihaoPENG-CityU/Awesome-Self-Evolving-AI-for-Agentic-Healthcare)]

- **knightnemo/Awesome-World-Models**
  [[💻 Repository](https://github.com/knightnemo/Awesome-World-Models)]

- **LMD0311/Awesome-World-Model**
  [[💻 Repository](https://github.com/LMD0311/Awesome-World-Model)]

<a id="industry-models-platforms"></a>

### 🏭 Industry Models / Platforms

- (*NVIDIA'25*) **Cosmos World Foundation Model**
  [[🌐 Platform](https://docs.nvidia.com/cosmos/index.html)] [[📝 Research](https://research.nvidia.com/labs/dir/cosmos1/)]
  > General-purpose world foundation model platform; extended to surgical simulation via **Cosmos-H-Surgical** and **Cosmos-H-Surgical-Simulator** (see [papers above](#surgical-simulation-and-embodied-healthcare)).

- (*NVIDIA'25*) **Holoscan AI Platform**
  [[🌐 Platform](https://docs.nvidia.com/holoscan/sdk-user-guide/index.html)]
  > Real-time AI inference platform for surgical robotics and medical device integration, enabling world-model-based decision support in the operating room.

- (*Siemens Healthineers'25*) **Digital Twin for Healthcare**
  [[🌐 Platform](https://www.siemens-healthineers.com/digital-health)]
  > Patient-specific digital twin technology for cardiac modeling, radiation therapy planning, and clinical decision support.

- (*OpenAI'26*) **GPT-Rosalind**
  [[📝 Blog](https://openai.com/index/introducing-gpt-rosalind/)] [[🌐 Life Sciences](https://openai.com/solutions/industries/life-sciences/)] [[🔗 Request access](https://openai.com/form/life-sciences-access/)] [[💻 Codex plugin](https://github.com/openai/plugins/tree/main/plugins/life-science-research)]

---

## 📣 Special Issues / Calls

### 2026

- **IEEE Transactions on Medical Imaging Special Issue on Large Multimodal & World Models in Medical Imaging**
  [[🌐 Call](https://ieeetmi.org/special-issue-world-model/)]

---

<a id="inclusion-criteria"></a>

## 📐 Inclusion Criteria

Papers in the main list must satisfy **all** of the following criteria. Calling a method a "world model," "digital twin," or "world modeling" is not sufficient by itself.

| Criterion | Required evidence |
|---|---|
| **Medical grounding** | The modeled system and evaluated task are directly biomedical, clinical, or healthcare-related. |
| **State** | The method represents a patient, organ, cell, molecule, procedure, population, or medical environment state. |
| **Dynamics** | It learns an executable model of state evolution across time, space, procedure steps, views, or interventions. This includes learned transitions, data-driven discovery of dynamical structure, and learned surrogate, residual, or closure components that generate evolving states or state distributions. |
| **Operational rollout** | The learned model is used for future-state prediction, simulation, counterfactual intervention, planning, or control, rather than only as a pretraining objective or a source of static features. |
| **Implemented evidence** | The paper implements and evaluates the learned state-evolution model or its use in an operational rollout, rather than only proposing a concept or benchmark. |

Learning-based surrogates trained on mechanistic simulations can qualify. Direct prediction of a future trajectory or post-intervention state can also qualify; autoregressive or multi-step rollout is not mandatory. In either case, evaluation must concern the modeled state evolution or its operational use, not merely a separate classifier or representation probe.

Fixed mechanistic ODE/PDE, agent-based, or discrete-event simulation does not qualify by itself. Parameter calibration, initial-state or hidden-state inversion, differentiable numerical solvers, downstream classification, policy learning, and optimization of a scalar plan score are insufficient unless a learned state-evolution component also meets the criteria above.

Action conditioning is not mandatory for autonomous physiological processes such as disease progression or cardiac motion. However, a paper claiming intervention, treatment, or control capability must model how actions change subsequent states. Action-conditioned predictions and in-model planning do not by themselves establish causal treatment effects or clinical benefit.

### 🧬 Taxonomy

Each main-list paper carries compact, controlled metadata so that methods with comparable modeled states and capabilities are easy to find.

| Field | Values | Meaning |
|---|---|---|
| **State** | `Patient`, `Physiology`, `Anatomy`, `Medical image`, `Procedure/Robot`, `Clinical workflow`, `Cell`, `Molecule`, `Population` | The primary medical or biological state advanced by the model. |
| **Dynamics** | `Temporal`, `Action-conditioned`, `Mechanistic`, `Spatial/view`, `Event sequence` | The transition structure implemented by the method. Multiple values may apply. |
| **Capability** | `Forecast`, `Simulate`, `Counterfactual`, `Plan`, `Control` | What the model's rollouts are used to accomplish. |
| **Assets** | `Code`, `Weights`, `Project`, `Paper only` | Public implementation or project resources linked by the paper entry. |

The labels describe demonstrated method capabilities, not claims inferred from a paper title. `Mechanistic` denotes physical or biological structure within an otherwise qualifying learned model, including physics-informed surrogates and hybrid dynamics; it does not independently establish eligibility.

---

<a id="project-information"></a>

## 📋 Project Information

### ⚖️ License

This repository uses separate licenses for content and code:

- **Catalog content ([CC BY 4.0](LICENSE-CONTENT)):** `README.md`, `CONTRIBUTING.md`, `CITATION.cff`, the pull request and issue templates, and original material in `assets/`, including the taxonomy, metadata, annotations, and qualification notes.
- **Code ([MIT](LICENSE)):** source code in `scripts/` and `tests/`, automation in `.github/workflows/`, and repository configuration such as `.lychee.toml`.

Linked or quoted papers, code repositories, datasets, trademarks, and other third-party materials retain their original rights and licenses; their inclusion here does not relicense them.

This content/code split applies to this revision and subsequent contributions. Earlier repository revisions remain available under the license notices included with those revisions.

### 📖 Citation

If this catalog supports your research, please cite the repository using the metadata in [CITATION.cff](CITATION.cff). GitHub also provides ready-to-use APA and BibTeX formats through **Cite this repository**.

### 🤝 Contributing

Contributions are welcome. Please read the [contribution guide](CONTRIBUTING.md) before proposing a paper or resource. Main-list paper submissions must provide source-grounded evidence for the modeled state, transition dynamics, rollout capability, and medical task. You can submit a pull request or [suggest a paper through the structured issue form](https://github.com/chengwang96/Awesome-World-Models-for-Healthcare/issues/new?template=01-paper-suggestion.yml).

Entry format:

```markdown
- (*Venue'YY*) **Paper Title**
  [[📝 Paper](link)] [[💻 Code](link)]
  **Metadata:** `State: Patient` · `Dynamics: Temporal + Action-conditioned` · `Capability: Simulate + Plan` · `Assets: Code`
  <details>
  <summary>Why it qualifies</summary>
  <p>Learns intervention-conditioned patient-state transitions and uses rollouts to compare treatment plans.</p>
  </details>
```

The pull request template includes the required scope evidence and review checklist. Conceptual work belongs under Survey Papers; static representation learning, ordinary conditional generation, benchmark-only work, and other work that does not meet the inclusion criteria are not counted in the main list.

### ✉️ Contact Us

If you have any questions or suggestions, please feel free to contact us via:

**Email:** chengwang@link.cuhk.edu.hk, zhihaopeng@cuhk.edu.hk

---

<a id="-star-history"></a>

[View this repository's star history on Star History](https://www.star-history.com/?repos=chengwang96%2FAwesome-World-Models-for-Healthcare&type=date&logscale=&legend=bottom-right).
