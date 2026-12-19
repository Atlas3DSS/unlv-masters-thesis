# Prior Art & Scholarly Attribution Lineage

Independent convergence is common in interdisciplinary work. We credit upstream foundations explicitly across every track so external reviewers can distinguish inherited prior art from our own falsifiable synthesis and empirical tests.

---

## 1. Anthropology, Qualitative Methodology, and Linguistics

- **Particularism, Thick Description, and Analytic Autoethnography:** Franz Boas (historical particularism), Clifford Geertz (1973, *The Interpretation of Cultures*), Leon Anderson (2006, analytic autoethnography), Robbins Burling (1964, cognition and componential analysis — basis of our Burling re-labeling permutation null).
- **Qualitative Preregistration & Human-AI Auditing:** Haven & Van Grootel (2019), Qualitative Data Repository (QDR), Open Science Framework (OSF), Buçinca et al. (2021, cognitive forcing functions), Fok & Weld (2024, verifiability in AI assistance), Parasuraman & Manzey (2010, automation bias).
- **Sociolinguistics, Phonology, and Kinship Economics:** William Labov (2001), Sali Tagliamonte & Alexandra D'Arcy (2009), Schulz et al. (*Science* 2019, Western kinship & psychology), Bittles & Black (*PNAS* 2010), Avner Greif (institutional kinship/coalitions), Hamamy (2012).
- **Comparative Folklore & Narrative Grammar:** Vladimir Propp (1928), Joseph Campbell (1949), Hans-Jörg Uther (ATU index), Jamie Tehrani (2013, phylogenetic analysis of ATU-333 *Little Red Riding Hood*).
- **Sign-Language Notation & Lexicography:** William Stokoe (1960/1970s), Valerie Sutton (SignWriting / FSW), Prillwitz et al. (HamNoSys), Trevor Johnston (*Signs of Australia* & Auslan Signbank), SignBank+ corpus.

## 2. Political Science, Microeconomics, and International Relations

- **Bounded Rationality & Goodhart's Law:** Herbert Simon (1955), Nelson Cowan (2001, working-memory `4`-chunk bound), Donald Campbell (1979), Marilyn Strathern (1997), Catalini et al. (2026).
- **Cellular Sheaves & Topological Data Analysis:** Jakob Hansen & Robert Ghrist (2021, discourse/opinion sheaves), Gunnar Carlsson.
- **Public Conflict & Institutional Archives:** Voteview (Lewis et al.), V-Dem Institute, UCDP (Uppsala Conflict Data Program), PITF, NORC General Social Survey (1972–2024).

## 3. Machine Learning, Memory Systems, and Representation Geometry

- **Linear Transformers & Fast Weight Programmers:** Jürgen Schmidhuber (1991, unnormalized linear Transformer / `FROM`/`TO` outer-product fast weights; 1992, learning to control fast-weight memories; 1993, internal spotlights of attention).
- **External / Pre-Computed KV-Cache Memory:** Yuhuai Wu et al. (ICLR 2022, *Memorizing Transformers*), Weizhi Wang et al. (NeurIPS 2023, *LongMem*), In Gim et al. (MLSys 2024, *Prompt Cache*), Lu et al. (2024, *TurboRAG*), Jiayi Yao et al. (EuroSys 2025, *CacheBlend*), Yang et al. (2025, *KVLink*), Ma et al. (2024, *Block Attention*).
- **Conditional Computation, Masks, and Batched Shared-Weight Adapters:** Yoshua Bengio (2013), Ethan Perez et al. (2018, *FiLM*), Arun Mallya & Svetlana Lazebnik (2018, *PackNet* / *Piggyback*), Hattie Zhou et al. (2019, *Supermasks*), Yeming Wen et al. (ICLR 2020, *BatchEnsemble*), Haokun Liu et al. (2022, *IA³*), Chen et al. (2023, *Punica* / *S-LoRA*), Su et al. & Tan et al. (2025, *Parametric RAG* / *DyPRAG*).
- **Sparse Offloaded Memory & Structured Pruning:** Guillaume Lample et al. (2019, *PKM*), Berges et al. (Meta 2024, *Memory Layers at Scale*), Huang et al. (ByteDance 2025, *UltraMem*), DeepSeek (2026, *Engram* conditional n-gram memory), Apple (2023, *LLM-in-a-Flash*), SJTU (2023, *PowerInfer*), SliceGPT / TEAL (2024).
- **Contraction & Hyperplane Geometry:** Jean-Jacques Slotine & Winfried Lohmiller (1998, contraction analysis), Thomas Zaslavsky (1975, hyperplane arrangements), Rich Sutton (2019, *The Bitter Lesson*), INTELLECT-4 RL / runtime atomic patterns (2026).

---

## What Is Distinct & Falsifiably Tested in This Thesis

1. **Methodological Coupling (FERM):** Enforcing machine-checked blind verification, append-only failure logging, and human attention-cost accounting across both qualitative anthropology and quantitative ML experiments under one shared protocol.
2. **Hybrid 3:1 DeltaNet / Full-Attention Tick-Tock NVMe KV-Cache Beaming:** Demonstrating empirically on `Qwen3.5-0.8B` and `Qwen3.5-4B` that beaming 4-bit pre-RoPE KV slabs exclusively into `5`–`7` of `8` full-attention `TOCK` layers (`0` DeltaNet fact prefill, `82.5 KB/TOCK`) achieves `100%` 1-hop, 2-hop, and 3-hop order-invariant recall, `32K` NoPE position invariance, and `17.08×` prefill speedup at `2,048` tokens — while documenting the exact `Q4 → Q3` cliff and identical-schema multi-slab interference boundary.
3. **Gauge-Permuted Tile-Aligned MLP-`I` Neural-FPGA Sockets:** Coupling exact `0`-ULP SwiGLU permutation symmetry with `tile = 128/256` physical loop truncation and cross-engine `0`-ULP determinism (`PyTorch` vs native C++/CUDA `sm_70`).
