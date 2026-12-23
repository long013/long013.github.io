---
permalink: /
title: ""
excerpt: ""
author_profile: true
redirect_from:
  - /about/
  - /about.html
star: "<sup>&#42;</sup>"
equal: "<sup>&#35;</sup>"
br: "<br>"
---

{% assign papers = site.data.home.papers %}
{% assign meetings = site.data.home.meetings %}
{% assign awards = site.data.home.awards %}
{% assign study = site.data.home.study %}
{% assign talks = site.data.home.talks %}

Welcome to my personal website! 😊 You can reach me at <weitong.long@outlook.com> or <weitong.long@pku.edu.cn> 📧. You can find the [full](assets/Weitong_Long_CV_Full.pdf) and [short](assets/Weitong_Long_CV.pdf) versions of my Curriculum Vitae here. You can find my Curriculum Vitae in [Chinese](assets/龙维桐_简历.pdf) here.
For a full list of my publications, please check [Google Scholar]({% include scholar-url.html %}).

I am Weitong Long (龙维桐). With over 8 years of experience as an interdisciplinary quantitative researcher, I specialise in integrated environmental-economic modelling and environmental impact assessment of food systems. My expertise lies in applying quantitative modelling approaches to explore mitigation options towards sustainable food systems. My PhD dissertation focuses on assessing the impacts of food system transformation options—such as supply-side and demand-side measures, and environmental policies—at the regional, national, and global levels. I employ an integrated environmental-economic modelling approach based on the general equilibrium framework that is able to represent regional consumption, production, environmental variables, and international trade with other regions.

I got my PhD in Environmental Economics from [Wageningen University & Research](https://www.wur.nl/) in Wageningen, the Netherlands, in January 2026. During my PhD, I was supervised by Associate Prof. Dr. [Xueqin Zhu](https://research.wur.nl/en/persons/xueqin-zhu), Associate Prof. Dr. [Hans-Peter Weikard](https://research.wur.nl/en/persons/hans-peter-weikard), Prof. Dr. [Oene Oenema](https://research.wur.nl/en/persons/oene-oenema) from [Wageningen University & Research](https://www.wur.nl/), as well as Prof. Dr. [Yong Hou](https://faculty.cau.edu.cn/hy100/list.htm) from [China Agricultural University](https://en.cau.edu.cn/). I conducted research for one year as a visiting PhD student at [China Agricultural University](https://en.cau.edu.cn/) in Beijing, China, under the supervision of Prof. Dr. [Yong Hou](https://faculty.cau.edu.cn/hy100/list.htm) from September 2020 to August 2021. Additionally, I conducted research for four months as a visiting PhD student at the [University of California, Davis](https://www.ucdavis.edu/) in Davis, the United States, under the supervision of Assistant Prof. Dr. [Luis M. Peña-Lévano](https://www.vetmed.ucdavis.edu/faculty/luis-m-pena-levano) from October 2024 to January 2025.

I was awarded the {{ awards.boya.link }} at [Peking University](https://english.pku.edu.cn/) in Beijing, China, where I have continued my work on general equilibrium modelling of food systems since April 2026. Building on my doctoral research, I work closely with Associate Prof. Dr. [Hancheng Dai](http://scholar.pku.edu.cn/hanchengdai) to further develop my modelling framework by incorporating a human health dimension, advancing the assessment of co-benefits across food, environment, and health systems.

## 🎀 Research Interests

- Sustainable food system transformations 🍽️
- Global food supply chains, international trade, and telecoupled impacts 🔁
- Climate change mitigation and air and water pollution control 🌎
- Interactions among food security, environmental sustainability, and human health 🌱
- Integrated environmental-economic-health modelling of food systems 💻

## 🔥 News

- *{{ awards.general.date }}* 💰 Awarded the **{{ awards.general.link }}** ({{ awards.general.note }}).
- *{{ meetings.geography.date }}* 💬 An oral presentation was delivered at the **{{ meetings.geography.link }}** ({{ meetings.geography.location }}).
- *{{ meetings.aaea.date }}* 💬 An oral presentation was delivered at the **{{ meetings.aaea.link }}** ({{ meetings.aaea.location }}).
- *{{ meetings.wcere.date }}* 💬 An oral presentation was delivered at the **{{ meetings.wcere.link }}** ({{ meetings.wcere.location }}).
- *{{ awards.best_paper.date }}* 🎉 Won the **{{ awards.best_paper.link }}** at the {{ meetings.ifama.link }} ({{ awards.best_paper.note }}).
- *{{ meetings.ifama.date }}* 💬 An oral presentation was delivered at the **{{ meetings.ifama.link }}** ({{ meetings.ifama.location }}).
- *{{ meetings.lamasus.date }}* 💬 A poster presentation was delivered at the **{{ meetings.lamasus.link }}** ({{ meetings.lamasus.location }}).
- *{{ study.defence }}* 🎓 Beyond grateful to receive my PhD today! This journey has been a rollercoaster of challenges and triumphs, but every hurdle has led to this moment. Huge thanks to my supervisors, colleagues, family, and friends for their unwavering support. 🎉🥳
- *{{ awards.boya.date }}* 💰 Awarded the **{{ awards.boya.link }}** at Peking University ({{ awards.boya.note }}).
- *{{ papers.briefing.announced }}* 🎉 One first-authored research briefing was featured in {% include paper-citation.html paper=papers.briefing news=true %}.
- *{{ papers.rebound.announced }}* 🎉 One first-authored research article was published online in {% include paper-citation.html paper=papers.rebound news=true %}.
- *{{ meetings.bonn.date }}* 💬 A poster presentation was delivered at the **{{ meetings.bonn.link }}** ({{ meetings.bonn.location }}).
- *{{ meetings.deare.date }}* 💬 An oral presentation was delivered at the **{{ meetings.deare.link }}** ({{ meetings.deare.location }}).
- *{{ study.davis_start }}* 😊 Started my four-month research visit as a PhD student at the **School of Veterinary Medicine, [University of California, Davis](https://www.ucdavis.edu/)** in Davis, the United States.
- *{{ papers.transformation.announced }}* 🎉 One first-authored research article was published in {% include paper-citation.html paper=papers.transformation news=true %}.
- *{{ awards.junior.date }}* 💰 Awarded the **{{ awards.junior.link }}** from the Wageningen School of Social Sciences (WASS) for a four-month research visit to the [University of California, Davis](https://www.ucdavis.edu/) ({{ awards.junior.note }}).
- *{{ meetings.leuven.date }}* 💬 An oral presentation was delivered at the **{{ meetings.leuven.link }}** ({{ meetings.leuven.location }}).
- *{{ meetings.ecgic.date }}* 💬 An oral presentation was delivered at the **{{ meetings.ecgic.link }}** ({{ meetings.ecgic.location }}).
- *{{ meetings.rennes.date }}* 💬 A poster presentation was delivered at the **{{ meetings.rennes.link }}** ({{ meetings.rennes.location }}).
- *{{ meetings.graz.date }}* 💬 An oral presentation was delivered at the **{{ meetings.graz.link }}** ({{ meetings.graz.location }}).
- *{{ awards.travel.date }}* 💰 Awarded the **{{ awards.travel.link }}** from the LEB Travel Fund to participate in the XVII EAAE Congress ({{ awards.travel.note }}).
- *{{ papers.pork.announced }}* 🎉 One co-authored research article was published online in {% include paper-citation.html paper=papers.pork news=true %}.
- *{{ papers.acidifiers.announced }}* 🎉 One second-authored research article was published in {% include paper-citation.html paper=papers.acidifiers news=true %}.
- *{{ papers.pig_production.announced }}* 🎉 One research article I co-first-authored was published in {% include paper-citation.html paper=papers.pig_production news=true %}.
- *{{ awards.csc.date }}* 💰 Awarded the **{{ awards.csc.link }}** from the China Scholarship Council (CSC) for study at [Wageningen University & Research](https://www.wur.nl/).
- *{{ awards.research.date }}* 💰 Awarded a **{{ awards.research.link }}** from the Sino-Dutch Agriculture Green Development (AGD) PhD Program for data collection ({{ awards.research.note }}).
- *{{ awards.thesis.date }}* 🏆 Awarded the **{{ awards.thesis.link }}** from the Chinese Society of Plant Nutrition and Fertiliser Science ({{ awards.thesis.note }}).
- *{{ papers.dietary.announced }}* 🎉 One second-authored research article was published in {% include paper-citation.html paper=papers.dietary news=true %}.

## 💼 Professional Experience

**College of Environmental Sciences and Engineering, [Peking University](https://english.pku.edu.cn/), Beijing, China**{{ page.br }}
*04/2026–03/2028 (expected) · Postdoctoral Researcher with the {{ awards.boya.link }}*

- **Supervisor:** Dr. [Hancheng Dai](http://scholar.pku.edu.cn/hanchengdai)

## 📖 Education

**Wageningen School of Social Sciences, [Wageningen University & Research](https://www.wur.nl/), Wageningen, the Netherlands**{{ page.br }}
*09/2020–{{ study.defence }} · PhD in Environmental Economics and Natural Resources*

- **Supervisors:** Dr. [Xueqin Zhu](https://research.wur.nl/en/persons/xueqin-zhu), Dr. [Hans-Peter Weikard](https://research.wur.nl/en/persons/hans-peter-weikard), Prof. Dr. [Oene Oenema](https://research.wur.nl/en/persons/oene-oenema), and Prof. Dr. [Yong Hou](https://faculty.cau.edu.cn/hy100/list.htm)
- **Program:** [The Sino-Dutch Agriculture Green Development (AGD) PhD Program](https://www.wur.nl/en/education/phd-programme/agd-phd-programme)
- **Dissertation:** *[Towards a sustainable food system in China: Insights from an integrated environmental-economic modelling approach](https://research.wur.nl/en/publications/towards-a-sustainable-food-system-in-china-insights-from-an-integ/)* (submitted in September 2025 and defended in January 2026)

**School of Veterinary Medicine, [University of California, Davis](https://www.ucdavis.edu/), Davis, the United States**{{ page.br }}
*{{ study.davis_start }}–{{ study.davis_end }} · Visiting PhD Student*

- **Supervisor:** Dr. [Luis M. Peña-Lévano](https://www.vetmed.ucdavis.edu/faculty/luis-m-pena-levano)

**College of Resources and Environmental Sciences, [China Agricultural University](https://en.cau.edu.cn/), Beijing, China**{{ page.br }}
*09/2020–08/2021 · Visiting PhD Student*

- **Supervisor:** Prof. Dr. [Yong Hou](https://faculty.cau.edu.cn/hy100/list.htm)

**College of Resources and Environmental Sciences, [China Agricultural University](https://en.cau.edu.cn/), Beijing, China**{{ page.br }}
*09/2018–06/2020 · Master of Agriculture in Plant Nutrition*

- **Supervisors:** Prof. Dr. [Yong Hou](https://faculty.cau.edu.cn/hy100/list.htm) and Dr. [Hongliang Wang](https://faculty.cau.edu.cn/whl1/)
- **Dissertation:** *Nitrogen footprint of China’s pig production and mitigation measures through feed management*

**College of Resources, [Hunan Agricultural University](https://en.hunau.edu.cn/), Changsha, China**{{ page.br }}
*09/2014–06/2018 · Bachelor of Agriculture in Agricultural Resources and Environment*

- **Second degree:** Bachelor of Arts in English

## 👾 Training Courses

**{{ meetings.geography.link }}**{{ page.br }}
*{{ meetings.geography.date }} · {{ meetings.geography.host }}, {{ meetings.geography.location }}*

- **Course:** Frontiers in Telecoupling and Metacoupling Research for Addressing Global Sustainability Challenges

**{{ meetings.lamasus.link }}**{{ page.br }}
*{{ meetings.lamasus.date }} · {{ meetings.lamasus.host }}, {{ meetings.lamasus.location }}*

- **Course:** Advanced Modelling Techniques for Land-Use and Policy Analysis

**{{ meetings.graz.link }}**{{ page.br }}
*{{ meetings.graz.date }} · {{ meetings.graz.host }}, {{ meetings.graz.location }}*

- **Course:** Transnational and Cascading Climate Risks and Adaptation

**Dynamic General Equilibrium Modelling Course**{{ page.br }}
*07/2021 · Victoria University & University of International Business and Economics, Beijing, China*

- **Course:** CHINAGEM, A Monash-Styled Dynamic Computable General Equilibrium Model of China

## 📝 Publications

***{{ page.equal }} equal contribution; {{ page.star }} corresponding author***

{% include scholar-metrics.html %}

1️⃣ **Peer-Reviewed Journal Articles (First Author)**

{% capture paper_list %}

- **Long, W.**, Zhu, X.{{ page.star }} {% include paper-citation.html paper=papers.briefing %}
- **Long, W.**, Zhu, X.{{ page.star }}, Weikard, H.-P., Oenema, O., Hou, Y.{{ page.star }} {% include paper-citation.html paper=papers.rebound %}

{% endcapture %}
{% include paper-box.html journal=papers.briefing.journal image="022bf7ec-b803-4ead-96bd-ed4c32a8b316" body=paper_list %}

{% capture paper_list %}

- **Long, W.**, Zhu, X.{{ page.star }}, Weikard, H.-P., Oenema, O., Hou, Y.{{ page.star }} {% include paper-citation.html paper=papers.transformation %}

{% endcapture %}
{% include paper-box.html journal=papers.transformation.journal image="8ad1c1ae-8d42-45df-82ac-38913f3912f6" body=paper_list %}

{% capture paper_list %}

- **Long, W.{{ page.equal }}**, Wang, H.{{ page.equal }}, Hou, Y.{{ page.star }}, Chadwick, D., Ma, Y., Cui, Z. & Zhang, F. {% include paper-citation.html paper=papers.pig_production %}

{% endcapture %}
{% include paper-box.html journal=papers.pig_production.journal image="66c9324f-4ced-4c7c-b769-2bfa838dcd68" body=paper_list %}

2️⃣ **Peer-Reviewed Journal Articles (Other)**

- Tong, B., Zhang, L., Hou, Y.{{ page.star }}, Oenema, O., **Long, W.**, Velthof, G., Ma, W. & Zhang, F. {% include paper-citation.html paper=papers.pork %}
- Tan, M., Hou, Y.{{ page.star }}, Zhang, T., Ma, Y., **Long, W.**, Gao, C., Liu, P., Fang, Q., Dai, G., Shi, S., Reijneveld, A. & Oenema, O. {% include paper-citation.html paper=papers.phosphorus %}
- Tan, M., Hou, Y.{{ page.star }}, Zhang, L., Shi, S., **Long, W.**, Ma, Y., Zhang, T. & Oenema, O. {% include paper-citation.html paper=papers.low_protein %}
- Tan, M., Hou, Y.{{ page.star }}, Zhang, L., Shi, S., **Long, W.**, Ma, Y., Zhang, T. & Oenema, O. {% include paper-citation.html paper=papers.nutrients %}
- Ma, Y., Hou, Y.{{ page.star }}, Dong, P., Velthof, G. L., **Long, W.**, Ma, L., Ma, W., Jiang, R. & Oenema, O. {% include paper-citation.html paper=papers.cooperation %}
- Wang, H., **Long, W.**, Chadwick, D., Zhang, X., Zhang, S., Piao, X.{{ page.star }} & Hou, Y.{{ page.star }} {% include paper-citation.html paper=papers.acidifiers %}
- Tan, M., Hou, Y.{{ page.star }}, Zhang, L., Shi, S., **Long, W.**, Ma, Y., Zhang, T., Li, F. & Oenema, O. {% include paper-citation.html paper=papers.manure %}
- Wang, H., **Long, W.**, Chadwick, D., Velthof, G. L., Oenema, O., Ma, W., Wang, J., Qin, W., Hou, Y.{{ page.star }} & Zhang, F. {% include paper-citation.html paper=papers.dietary %}

## 📜 Working Papers

***{{ page.equal }} equal contribution; {{ page.star }} corresponding author***

- **Long, W.**, Zhu, X.{{ page.star }}, Hou, Y.{{ page.star }}, Peña-Lévano, L. M., Garcia-Covarrubias, L., Boy, K.-F. (2026). **Trade-induced land-use change may undermine the global climate benefits of China’s dietary and afforestation policies**. *[full paper available upon request] (submitted)*.
- Lan, Y.{{ page.equal }}, **Long, W.{{ page.equal }}**, Zamani, O., Chai, L., Zhuang, M., Fu, B., Yang, Y., Liu, G.G., Xie, Y.{{ page.star }} & Dai, H.{{ page.star }} (2026). **Joint fertilizer and food trade disruptions at the Strait of Hormuz amplify global food insecurity**. *[full paper available upon request] (submitted)*.

## 💬 Conference Presentations

***{{ page.star }} indicates presenter***

- **Long, W.{{ page.star }}**, Yin, C., Ni, Z., Lan, X., Li, Z., Ni, X. & Yao, S. ({{ meetings.geography.date }}). Metacoupled impacts of a global dietary shift on environmental sustainability and human health. An oral presentation delivered at the **{{ meetings.geography.link }}**, {{ meetings.geography.location }}.
- **Long, W.**, Zhu, X., Hou, Y., Peña-Lévano, L. M.{{ page.star }}, Garcia-Covarrubias, L., Boy, K.-F. ({{ meetings.aaea.date }}). {{ talks.leakage }}. An oral presentation delivered at the **{{ meetings.aaea.link }}**, {{ meetings.aaea.location }}.
- **Long, W.**, Zhu, X.{{ page.star }}, Hou, Y., Peña-Lévano, L. M., Garcia-Covarrubias, L., Boy, K.-F. ({{ meetings.wcere.date }}). {{ talks.leakage }}. An oral presentation delivered at the **{{ meetings.wcere.link }}**, {{ meetings.wcere.location }}.
- **Long, W.**, Zhu, X., Hou, Y., Peña-Lévano, L. M.{{ page.star }}, Garcia-Covarrubias, L., Boy, K.-F. ({{ meetings.ifama.date }}). {{ talks.leakage }}. An oral presentation delivered at the **{{ meetings.ifama.link }}**, {{ meetings.ifama.location }}.
- **Long, W.{{ page.star }}**, Zhu, X., Hou, Y., Peña-Lévano, L. M., Garcia-Covarrubias, L., Boy, K.-F. ({{ meetings.lamasus.date }}). {{ talks.leakage }}. A poster presentation delivered at the **{{ meetings.lamasus.link }}**, {{ meetings.lamasus.host }}, {{ meetings.lamasus.location }}.
- **Long, W.**, Zhu, X., Hou, Y., Peña-Lévano, L. M.{{ page.star }}, Garcia-Covarrubias, L., Boy, K.-F. ({{ meetings.bonn.date }}). Land-use emission leakages from China’s dietary shift and afforestation amplify food insecurity and economic losses under the 2 °C target. A poster presentation delivered at the **{{ meetings.bonn.link }}**, {{ meetings.bonn.location }}.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. ({{ meetings.deare.date }}). Quantifying the environmental and economic impacts of upcycling food waste and food processing by-products as animal feed: A general equilibrium approach. An oral presentation delivered at the **{{ meetings.deare.link }}**, {{ meetings.deare.location }}.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. ({{ meetings.leuven.date }}). {{ talks.feeding }}. An oral presentation delivered at the **{{ meetings.leuven.link }}**, {{ meetings.leuven.location }}.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. ({{ meetings.ecgic.date }}). {{ talks.feeding }}. An oral presentation delivered at the **{{ meetings.ecgic.link }}**, {{ meetings.ecgic.location }}.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. (05/2024). The asymmetric impacts of feeding China’s monogastric livestock with food waste on food security and environmental sustainability. An oral presentation delivered at the **9th Sino-Dutch Agriculture Green Development (AGD) Symposium**, Wageningen University & Research, Wageningen, the Netherlands.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. ({{ meetings.rennes.date }}). {{ talks.integrated }}. A poster presentation delivered at the **{{ meetings.rennes.link }}**, {{ meetings.rennes.location }}.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. ({{ meetings.graz.date }}). {{ talks.integrated }}. An oral presentation delivered at the **{{ meetings.graz.link }}**, {{ meetings.graz.host }}, {{ meetings.graz.location }}.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. (02/2023). Environmental trade-offs of dietary structure change can be alleviated by cleaner technology and emission restriction. An oral presentation delivered at the **7th Sino-Dutch Agriculture Green Development (AGD) Symposium**, Wageningen University & Research, Wageningen, the Netherlands.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. (10/2022). An environmental-economic framework for assessing the impacts of adjustments in crop and livestock systems. An oral presentation delivered at the **Wageningen School of Social Sciences (WASS) PhD Day 2022**, Wageningen University & Research, Wageningen, the Netherlands.

## 🎤 Seminar Talks

***{{ page.star }} indicates presenter***

- **(Invited) Long, W.{{ page.star }}** (11/2026). {{ talks.policy }}. An oral presentation delivered at the **New Student Orientation Programme at Sanya Institute**, China Agricultural University, Sanya, China (online).
- **(Invited) Long, W.{{ page.star }}** (06/2026). Challenges and opportunities of food system transformations: Growth and insights from the Sino-Dutch Agriculture Green Development (AGD) PhD Program. An oral presentation delivered at the **Plant Nutrition Weekly Seminar**, China Agricultural University, Beijing, China (online).
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. (04/2024). {{ talks.feeding }}. An oral presentation delivered at the **EconMonday Weekly Lunch Seminar**, Wageningen University & Research, Wageningen, the Netherlands.
- **(Invited) Long, W.{{ page.star }}** (12/2023). {{ talks.policy }}. An oral presentation delivered at the **Plant Nutrition Weekly Seminar**, China Agricultural University, Beijing, China (online).
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. (06/2023). Exploring options for sustainable food systems in China: An integrated environmental-economic modelling approach. An oral presentation delivered at the **EconMonday Weekly Lunch Seminar**, Wageningen University & Research, Wageningen, the Netherlands.
- **Long, W.{{ page.star }}**, Zhu, X., Weikard, H.-P., Oenema, O., Hou, Y. (11/2022). The global environmental consequences of adjustments in the food systems in China. An oral presentation delivered at the **EconMonday Weekly Lunch Seminar**, Wageningen University & Research, Wageningen, the Netherlands.

## 📊 Research Projects

- *03/2026–02/2029* **International Cooperation Project, National Key R&D Program of China (MOST)** · Research on China’s Carbon-Neutrality Transition Pathways Considering Equity of Climate Responsibility and Sustainable Development (CNY 700,000; key team member)
- *12/2023–11/2028* **Key Project, National Key R&D Program of China (MOST)** · Impacts of Compound Climate Extremes on Natural and Socioeconomic Systems in the Yangtze River Basin (CNY 985,000; key team member)

## 🏆 Grants and Awards

- *{{ awards.general.date }}* {{ awards.general.link }} ({{ awards.general.note }})
- *{{ awards.best_paper.date }}* {{ awards.best_paper.link }}, IFAMA 2026 World Conference ({{ awards.best_paper.note }})
- *{{ awards.boya.date }}* {{ awards.boya.link }} at Peking University ({{ awards.boya.note }})
- *{{ awards.junior.date }}* {{ awards.junior.link }} from WASS for a four-month research visit to UC Davis ({{ awards.junior.note }})
- *{{ awards.travel.date }}* {{ awards.travel.link }} from the LEB Travel Fund to participate in the XVII EAAE Congress ({{ awards.travel.note }})
- *02/2023* Honorarium for co-organising the 6th and 7th Sino-Dutch AGD Symposia (EUR 1,000; in charge)
- *02/2021* Educational Backpack from WASS for taking courses and attending conferences (EUR 3,500; in charge)
- *{{ awards.research.date }}* {{ awards.research.link }} from the Sino-Dutch AGD PhD Program for data collection ({{ awards.research.note }})
- *{{ awards.csc.date }}* {{ awards.csc.link }} from the China Scholarship Council (CSC) for study at Wageningen University
- *{{ awards.thesis.date }}* {{ awards.thesis.link }} from the Chinese Society of Plant Nutrition and Fertiliser Science ({{ awards.thesis.note }})
- *10/2019* First-Class Academic Scholarship for Master’s Students at China Agricultural University (top 1%)
- *11/2018* First Prize in the English Speech Contest at China Agricultural University (top 1%)

## 👩‍🏫 Teaching Experience

**Systems Analysis and Systems Thinking (PhD level, 1.5 ECTS)**{{ page.br }}
*11/2025 · China Agricultural University, Beijing, China*

- Assisted Prof. Yong Hou in teaching the course and taught the module on the economic analysis of food systems
- Organised tutorials, helped PhD students with modelling and programming, and graded assignments

**ENR32806: Economic Modelling of Sustainability Challenges (MSc level, 6 ECTS)**{{ page.br }}
*Spring 2023 and 2024 · Wageningen University & Research, Wageningen, the Netherlands*

- Assisted Dr. Xueqin Zhu and Dr. Jack Peerlings in teaching the course
- Organised tutorials, helped master’s students with modelling and programming, and graded assignments

**ENR22806: Principles of Climate Change Economics and Policy (MSc level, 6 ECTS)**{{ page.br }}
*Winter 2022 · Wageningen University & Research, Wageningen, the Netherlands*

- Assisted Dr. Xueqin Zhu and Dr. Ina Möller in teaching the course
- Provided feedback on master’s students’ literature reviews and graded assignments

## 🪁 Mentoring Experience

**Master’s Thesis Co-Supervisor (03/2022–05/2024)**{{ page.br }}
*Wageningen University & Research, Wageningen, the Netherlands*

- Co-supervised Jia Zhou with Dr. Xueqin Zhu on the master’s thesis “Exploring optimal cover crop management practice in China Loess Plateau by model simulation and mathematical programming”
- Co-supervised Huangshu Zhao with Dr. Hans-Peter Weikard on the master’s thesis “Optimising county-level manure redistribution in Handan, China to balance economic and environmental benefits”
- Co-supervised Kehan Qiu with Dr. Rolf Groeneveld on the master’s thesis “A computable general equilibrium model for evaluating the economic impact of biofuel policy in the Netherlands”

**Chair of the Master’s Thesis Ring (01/2022–12/2022)**{{ page.br }}
*Wageningen University & Research, Wageningen, the Netherlands*

- Organised weekly sessions to help master’s students write clearer, more concise theses
- Facilitated peer feedback to help master’s students improve their writing

## 💡 Academic Service

- **Early Career Editorial Board Member**: Carbon Footprints (2026–2028)
- **Journal Reviewer**: Nature Food (2025)
- **Parallel Session Chair and Discussant**: The 29th Annual Conference of the EAERE (2024)
- **Conference Co-Organiser**: The 6th and 7th Sino-Dutch AGD Symposia (2022–2023)
- **Conference Paper Reviewer**: The XVIII EAAE Congress (2025)
- **Conference Abstract Reviewer**: The 2024, 2025, and 2026 AAEA Annual Meetings (2024–2026)

## 💻 Skills

- **Programming**: General Algebraic Modeling System (GAMS, advanced, e.g. model development), General Equilibrium Modelling Package (GEMPACK, intermediate), Python (intermediate), and R (intermediate)
- **Modelling**: Applied general equilibrium (AGE) modelling, life cycle assessment (LCA), input-output (I-O) analysis, material flow analysis (MFA), and meta-analysis
- **Software**: ArcGIS, SimaPro, GitHub, LaTeX, and Microsoft Office
- **Languages**: Chinese (native), English (strong reading, writing and speaking skills; IELTS 7.0)

## 🤝 Professional Association Memberships

- [American Economic Association (AEA)](https://www.aeaweb.org/)
- [Agricultural & Applied Economics Association (AAEA)](https://www.aaea.org/)
- [Association of Environmental and Resource Economists (AERE)](https://www.aere.org/)
- [European Economic Association (EEA)](https://eeassoc.org/)
- [European Association of Agricultural Economists (EAAE)](https://eaae.org/)
- [European Association of Environmental and Resource Economists (EAERE)](https://www.eaere.org/)
- [American Geophysical Union (AGU)](https://www.agu.org/)
- [European Geosciences Union (EGU)](https://www.egu.eu/)
- [International Society for Industrial Ecology (ISIE)](https://is4ie.org/)
- [Global Trade Analysis Project (GTAP) Network](https://www.gtap.agecon.purdue.edu/)
