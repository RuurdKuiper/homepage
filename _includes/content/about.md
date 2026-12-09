<div class="about-layout">
<div class="about-layout__intro" markdown="1">

I am an Assistant Professor in AI and NLP for Healthcare at UMC Utrecht. My work combines clinically grounded machine learning, natural language processing, and practical deployment, with a focus on making AI systems useful and trustworthy in real clinical workflows.

</div>

<aside class="about-layout__demo" aria-labelledby="model-demo-heading">

<h3 id="model-demo-heading">Try my own Diffusion Language Model (DLM)!</h3>

<div class="model-demo">
  <iframe
    src="https://ruurd-tini-lad.hf.space/"
    title="Interactive tini-lad language model demo"
    loading="lazy"
    allow="clipboard-write"
  ></iframe>
  <p class="model-demo__footer">
    The demo may take a moment to wake up. <a href="https://huggingface.co/spaces/Ruurd/tini-lad">Open tini-lad on Hugging Face</a>.
  </p>
</div>

</aside>

<div class="about-layout__content" markdown="1">

## News

<div class="news-list">
<article class="news-card news-card--with-image">
<a class="news-card__media" href="{{ '/images/news/heliyon.png' | relative_url }}" aria-haspopup="dialog">
  <img src="{{ '/images/news/heliyon.png' | relative_url }}" alt="Title, authors and highlights of our Heliyon paper on realistic expectations and quality control for LLMs in healthcare" width="96" height="96" loading="lazy">
</a>
<div class="news-card__body" markdown="1">

<h3>LLMs in healthcare: realistic expectations and quality control</h3>
<p class="news-date"><time datetime="2026-12-09">9 December 2026</time></p>

Our new **Heliyon** paper, co-first authored with Richard Bartels, argues for realistic expectations and rigorous quality control for LLMs in healthcare. One of my first projects after joining the Julius Center, it spent over two years in an extended editorial and peer-review process. Some references and examples now show their age (GPT-4!), but the central message remains relevant.

[Read the paper](https://www.sciencedirect.com/science/article/pii/S2405844026013526)

</div>
</article>
<article class="news-card news-card--with-image">
<a class="news-card__media" href="{{ '/images/news/unam-conference.png' | relative_url }}" aria-haspopup="dialog">
  <img src="{{ '/images/news/unam-conference.png' | relative_url }}" alt="Participants at the inaugural IBS Namibia Region Conference at UNAM" width="96" height="96" loading="lazy">
</a>
<div class="news-card__body" markdown="1">

<h3>LLMs for biostatistics at UNAM</h3>
<p class="news-date"><time datetime="2026-11-18">18</time>–<time datetime="2026-11-19">19 November 2026</time></p>

I led an invited workshop on LLMs for biostatistics with Vusumuzi Mabasa at UNAM, part of the first International Biometric Society Namibia Region Conference.

[Conference recap](https://www.linkedin.com/posts/unam-researchimpact-researchexcellence-ugcPost-7533571752543612929-DNa0/) · [Workshop details](https://za.linkedin.com/in/ssacab-programme-989125283)

</div>
</article>
<article class="news-card news-card--with-image">
<a class="news-card__media" href="{{ '/images/news/clinical-trials.png' | relative_url }}" aria-haspopup="dialog">
  <img src="{{ '/images/news/clinical-trials.png' | relative_url }}" alt="Graphical abstract of the study on pregnancy and breastfeeding exclusions" width="96" height="96" loading="lazy">
</a>
<div class="news-card__body" markdown="1">

<h3>Pregnancy and breastfeeding exclusions in clinical trials</h3>
<p class="news-date"><time datetime="2026-11-09">9 November 2026</time></p>

Our new paper with Jera Gurakuqi and colleagues in the **British Journal of Clinical Pharmacology** finds that many pregnancy and breastfeeding exclusions in cardiovascular trials lack supporting drug safety evidence.

[Read the paper](https://doi.org/10.1002/bcp.70897) · [LinkedIn post](https://lnkd.in/p/eMhaMw6e)

</div>
</article>
<article class="news-card news-card--with-image">
<a class="news-card__media" href="{{ '/images/news/byod.gif' | relative_url }}" aria-haspopup="dialog">
  <img src="{{ '/images/news/byod.gif' | relative_url }}" alt="BYOD diffusion language model demonstration" width="96" height="96" loading="lazy">
</a>
<div class="news-card__body" markdown="1">

<h3>BYOD: Build Your Own DLM — on arXiv</h3>
<p class="news-date"><time datetime="2026-10-30">30 October 2026</time></p>

Our new preprint with Robert A. Bagheri turns autoregressive models into efficient diffusion language models.

{% assign byod = site.data.projects | where: 'id', 'byod' | first %}
{% for link in byod.links %}[{{ link.label }}]({{ link.url }}){% unless forloop.last %} · {% endunless %}{% endfor %}

</div>
</article>
<article class="news-card news-card--with-image">
<a class="news-card__media" href="{{ '/images/news/aap.png' | relative_url }}" aria-haspopup="dialog">
  <img src="{{ '/images/news/aap.png' | relative_url }}" alt="AAP 2026 workshop website with a view of Utrecht" width="96" height="96" loading="lazy">
</a>
<div class="news-card__body" markdown="1">

<h3>AAP workshop</h3>
<p class="news-date"><time datetime="2026-10-18">18 October 2026</time></p>

Robert Bagheri and I hosted **Alternative Architectures and Paradigms** at INLG 2026 in Utrecht, exploring new directions for language generation. [View the program](https://aap-inlg.github.io/program/).

</div>
</article>
</div>

## Research interests

- Clinical use of large language models
- AI-assisted medical documentation workflows
- Trustworthy evaluation of healthcare AI
- Medical image analysis and clinically grounded ML
- Alternative architectures and generative paradigms for LLMs

## Current focus

I work on AI and NLP methods that support clinicians without losing sight of clinical context, methodological rigor, or practical usability. That includes evaluation design, workflow integration, and collaboration across technical and clinical domains. In the meantime, I also try to develop more efficient LLM methods, for example through diffusive generation, which you can try out on this page!

</div>
</div>
