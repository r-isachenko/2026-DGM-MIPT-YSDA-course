"""Seminar 12 slide content: ODE view of sampling, samplers as solvers, video diffusion.

Same slide schema as Seminar 11 (consumed by build.py, render.cjs and script.py).
English slide text, Russian speaker notes. Toy numbers come from plots.py / numbers.json.
"""

REFS = {
    'sde': ['Song et al. · Score SDE · 2021', 'https://arxiv.org/abs/2011.13456'],
    'ddim': ['Song, Meng, Ermon · DDIM · 2021', 'https://arxiv.org/abs/2010.02502'],
    'edm': ['Karras et al. · EDM · 2022', 'https://arxiv.org/abs/2206.00364'],
    'dpm': ['Lu et al. · DPM-Solver · 2022', 'https://arxiv.org/abs/2206.00927'],
    'dpmpp': ['Lu et al. · DPM-Solver++ · 2022', 'https://arxiv.org/abs/2211.01095'],
    'unipc': ['Zhao et al. · UniPC · 2023', 'https://arxiv.org/abs/2302.04867'],
    'rf': ['Liu, Gong, Liu · Rectified Flow · 2022', 'https://arxiv.org/abs/2209.03003'],
    'fm': ['Lipman et al. · Flow Matching · 2022', 'https://arxiv.org/abs/2210.02747'],
    'sd3': ['Esser et al. · Scaling Rectified Flow Transformers (SD3) · 2024', 'https://arxiv.org/abs/2403.03206'],
    'cfg': ['Ho, Salimans · Classifier-Free Guidance · 2022', 'https://arxiv.org/abs/2207.12598'],
    'kdiff': ['k-diffusion · reference sampler implementations', 'https://github.com/crowsonkb/k-diffusion'],
    'vdm': ['Ho et al. · VDM · 2022', 'https://arxiv.org/abs/2204.03458'],
    'animatediff': ['Guo et al. · AnimateDiff · 2023', 'https://arxiv.org/abs/2307.04725'],
    'svd': ['Blattmann et al. · SVD · 2023', 'https://arxiv.org/abs/2311.15127'],
    'cogvideox': ['Yang et al. · CogVideoX · 2024', 'https://arxiv.org/abs/2408.06072'],
    'hunyuan': ['Kong et al. · HunyuanVideo · 2024', 'https://arxiv.org/abs/2412.03603'],
    'ltx': ['HaCohen et al. · LTX-Video · 2024', 'https://arxiv.org/abs/2501.00103'],
    'wan': ['Wan Team · Wan 2.1 paper · 2025', 'https://arxiv.org/abs/2503.20314'],
    'wan21': ['Wan 2.1 · official repository', 'https://github.com/Wan-Video/Wan2.1'],
    'wan22': ['Wan 2.2 · official repository', 'https://github.com/Wan-Video/Wan2.2'],
    'wandiff': ['Diffusers · Wan pipelines', 'https://huggingface.co/docs/diffusers/api/pipelines/wan'],
    'rope': ['Su et al. · RoPE · 2021', 'https://arxiv.org/abs/2104.09864'],
    'teacache': ['Liu et al. · TeaCache · 2024', 'https://arxiv.org/abs/2411.19108'],
    'df': ['Chen et al. · Diffusion Forcing · 2024', 'https://arxiv.org/abs/2407.01392'],
    'dmd': ['Yin et al. · Distribution Matching Distillation · 2023', 'https://arxiv.org/abs/2311.18828'],
    'causvid': ['Yin et al. · CausVid · 2024', 'https://arxiv.org/abs/2412.07772'],
    'selfforcing': ['Huang et al. · Self Forcing · 2025', 'https://arxiv.org/abs/2506.08009'],
    'hunyuan15': ['Tencent Hunyuan · HunyuanVideo 1.5 repository · 2025', 'https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5'],
    'cogvideo_repo': ['THUDM / zai-org · CogVideo repository', 'https://github.com/zai-org/CogVideo'],
    'songblog': ['Yang Song · score-based modeling blog · 2021', 'https://yang-song.net/blog/2021/score/'],
    'rfblog': ['Rectified flow tutorial blog · 2024', 'https://rectifiedflow.github.io/blog/2024/diffusion/'],
    'sora': ['OpenAI · Sora technical report · 2024', 'https://openai.com/index/video-generation-models-as-world-simulators/'],
    'videoldm': ['Blattmann et al. · Video LDM · 2023', 'https://arxiv.org/abs/2304.08818'],
    'schedulers': ['Diffusers · schedulers overview', 'https://huggingface.co/docs/diffusers/api/schedulers/overview'],
    'wancode': ['Wan 2.1 · model code', 'https://github.com/Wan-Video/Wan2.1/blob/main/wan/modules/model.py'],
    'cogdiff': ['Diffusers · CogVideoX pipeline', 'https://huggingface.co/docs/diffusers/api/pipelines/cogvideox'],
    'ltxdiff': ['Diffusers · LTX-Video pipeline', 'https://huggingface.co/docs/diffusers/api/pipelines/ltx_video'],
    'ediffi': ['Balaji et al. · eDiff-I · 2022', 'https://arxiv.org/abs/2211.01324'],
}

TOY = 'Toy measurement: exact denoiser of a 6-component 2D Gaussian mixture, so every error is a solver error.'

SLIDES = []


def slide(key, title, minutes, notes, transition='', **kw):
    s = dict(key=key, title=title, text=kw.pop('text', ''), eq=kw.pop('eq', []), diagram=None, extras=kw.pop('extras', []),
             figure=kw.pop('figure', None), takeaway=kw.pop('takeaway', ''), notes=notes,
             refs=kw.pop('refs', []), table=kw.pop('table', None), minutes=minutes, transition=transition)
    s.update(kw)
    SLIDES.append(s)


# =============================================================================== cover
slide('cover', 'ODE samplers and\nvideo diffusion', 1,
      'Сказать: Сегодня одна сквозная мысль. Обученная диффузионная или flow-модель задаёт векторное поле, а генерация — это численное решение ODE. Валюта сэмплирования — число вызовов сети. В первой части сравним решатели на игрушке, где ответ известен точно. Во второй посмотрим, как устроены видео-модели: там один вызов обрабатывает десятки тысяч токенов, и каждое архитектурное решение либо удешевляет вызов, либо сокращает их число. В третьей — как генерировать видео потоком.\n\n'
      'Показать: Три части на титульном слайде: сэмплирование как ODE, архитектуры видео, потоковое видео.',
      'Начнём с эксперимента: одна и та же модель, четыре разных сэмплера.',
      text='Sampling as solving an ODE · DDIM, Heun, DPM-Solver++, UniPC<br>Video architectures: Wan, HunyuanVideo, CogVideoX, LTX-Video<br>Streaming video: CausVid, Self Forcing',
      takeaway='Seminar 12 · MIPT / YSDA<br>10 December 2026')

# =============================================================================== part A · sampling = solving an ODE
slide('one_model', 'One denoiser, four samplers', 2,
      'Сказать: Здесь нет обученной сети. Данные — смесь шести гауссиан, и оптимальный денойзер E[x₀ | x] выписывается в закрытом виде. Значит модель идеальна, и всё, чем отличаются панели, — это сэмплер. Слева цель: разброс внутри моды 0.12. Euler (на той же сетке он совпадает с DDIM) на 10 вызовах делает моды шире — 0.17. Heun на 11 вызовах промахивается сильнее всех: моды превращаются в звёздочки, разброс 0.32. DPM-Solver++ 2M на тех же 10 вызовах почти попадает — 0.12.\n\n'
      'Вопрос: Модель одна и та же. Откуда разница?\n\n'
      'Ответ: Только из численного интегрирования. Сэмплер — это решатель уравнения, и при 10 шагах решатели ошибаются по-разному.\n\n'
      'Если спросят: Heun второго порядка, но при 5–6 огромных шагах его коррекция вычисляется в точке, куда Эйлер «перелетел», и это хуже, чем вообще без коррекции. Ниже мы это измерим.',
      'Чтобы говорить о решателях, уточним, какое уравнение они решают.',
      text='The denoiser is exact. Only the sampler changes; every panel costs 10–11 network calls (NFE).',
      figure='ode_one_model.png', layout='focus',
      question='The model is identical in all panels. Where does the difference come from?',
      observation='Only from numerical integration: at 10 calls each solver makes a different discretisation error. Heun even loses to Euler here.',
      takeaway='A sampler is a numerical method; NFE is its budget.', refs=['edm', 'kdiff'], details=TOY)

slide('sde_ode', 'Reverse SDE and probability-flow ODE', 3,
      'Сказать: Напомню результат из темы про SDE. Слева оригинальный рисунок Song et al.: прямой процесс превращает данные в шум, обратный — шум в данные. Цветные дрожащие линии — траектории обратной SDE: на каждом шаге добавляется свежий шум. Белые гладкие линии — probability-flow ODE: шума нет, и каждая точка шума однозначно переходит в точку данных. Фон — плотность p_t, одна и та же для обоих уравнений. Справа анимация из блога про rectified flow: из одного гауссиана в одно и то же распределение идут ломаные стохастические и гладкие детерминированные пути. Распределения в конце одинаковые; отличаются только пути. Гладкие пути мы и будем решать численно. Формулы — по клавише M.\n\n'
      'Показать: На ролике ломаные и гладкие линии приходят в одно облако точек.\n\n'
      'Если спросят: На рисунке общий снос f; формулы в M записаны для VE-случая x = x₀ + σε, где f = 0 и g² dt = d(σ²). Тогда ODE становится dx/dσ = −σ∇log p_σ(x).',
      'Обоим уравнениям нужна одна и та же величина — score. Выразим её через денойзер.',
      text=r'Same marginals \(p_t\), different paths: the reverse SDE adds fresh noise, the probability-flow ODE maps each noise sample to one data sample.',
      figures=['papers/sde_teaser.png', 'videos/rf_sde_vs_ode.mp4'],
      figure_labels=['Song et al. 2021, Fig. 2: SDE paths and ODE paths (white)', 'Stochastic and deterministic paths (rectified-flow blog, 2024)'],
      layout='gallery', display_eq=[],
      eq=[r'd\mathbf x=-g(t)^2\,\nabla_{\mathbf x}\log p_t(\mathbf x)\,dt+g(t)\,d\bar{\mathbf w}\qquad\text{(reverse SDE)}',
          r'd\mathbf x=-\tfrac12\,g(t)^2\,\nabla_{\mathbf x}\log p_t(\mathbf x)\,dt\qquad\text{(probability-flow ODE)}'],
      details='Written for the variance-exploding case x = x₀ + σ(t)ε, so f = 0 and g(t)² = dσ²/dt. Both equations need only the score of the noisy marginal.',
      takeaway='Deterministic sampling = integrating the probability-flow ODE.', refs=['sde', 'rfblog', 'edm'])

slide('denoiser', 'The denoiser is all a sampler needs', 3,
      'Сказать: Все параметризации — ε, x₀, score, velocity — несут одну и ту же информацию. По формуле Твиди score выражается через оптимальный денойзер D(x, σ) = E[x₀ | x]. На картинке одна и та же шумная точка x и три догадки денойзера при разных σ. При огромном σ шум может объяснить что угодно, и лучшая догадка — среднее данных. При σ = 1 догадка уже сместилась к ближайшим модам. При σ = 0.3 денойзер уверен и указывает на одну моду. Подставив D в ODE, получаем простую форму: dx/dσ = (x − D)/σ — поле указывает от точки к догадке денойзера.\n\n'
      'Показать: Красная, жёлтая и зелёная звёздочки для одного и того же x.\n\n'
      'Если спросят: ε̂ = (x − D)/σ — ровно то, что выдаёт ε-предсказывающая сеть. Поэтому любой сэмплер можно писать «через D», не зная, как обучали сеть.',
      'Посмотрим, что делает один шаг Эйлера в этой форме.',
      figure='ode_denoiser.png', layout='visual',
      steps=[['Tweedie', r'Score \(=(D-x)/\sigma^2\): the denoiser carries all the information.'],
             ['ε and v', r'\(\hat\epsilon=(x-D)/\sigma\); for rectified flow \(v=(x_t-D)/t\).'],
             ['ODE in σ', 'The field points from x toward the guess D.']],
      eq=[r'\nabla_{\mathbf x}\log p_\sigma(\mathbf x)=\frac{D(\mathbf x,\sigma)-\mathbf x}{\sigma^2},\qquad D(\mathbf x,\sigma)=\mathbb E[\mathbf x_0\mid\mathbf x]',
          r'\frac{d\mathbf x}{d\sigma}=\frac{\mathbf x-D(\mathbf x,\sigma)}{\sigma}'],
      display_eq=[r'\frac{d\mathbf x}{d\sigma}=\frac{\mathbf x-D(\mathbf x,\sigma)}{\sigma}'],
      details='EDM form of the probability-flow ODE for x = x₀ + σε. A VP model is handled by rescaling x by its signal coefficient, which does not change the trajectories in these coordinates.',
      takeaway='Every parameterisation is a way to output D(x, σ).', refs=['edm', 'sde'])

slide('ddim_euler', 'DDIM and flow matching are the same Euler step', 4,
      'Сказать: Сделаем один шаг Эйлера из σ в σ′. Подставляем производную (x − D)/σ и после одной строки алгебры получаем x′ = D + (σ′/σ)(x − D). Это в точности формула DDIM: оценили x₀, оценили шум, собрали точку на новом уровне шума. Геометрически шаг идёт по прямой от x к D и сохраняет долю σ′/σ пути. Пунктир — точная траектория: шаг Эйлера с неё сходит, это и есть ошибка первого порядка. Для rectified flow x_t = (1 − t)x₀ + tε делим на 1 − t и получаем ту же задачу с σ = t/(1 − t); шаг Эйлера по t снова даёт D + (t′/t)(x − D). Поэтому FlowMatchEulerDiscreteScheduler в SD3 и FLUX — это тот же DDIM.\n\n'
      'Показать: x, D и x′ лежат на одном отрезке.\n\n'
      'Вопрос: Почему детерминированный DDIM уже работал на 50 шагах?\n\n'
      'Ответ: Это Эйлер в координатах, где D на большей части пути меняется медленно, поэтому первого порядка хватает.\n\n'
      'Если спросят: «Прямые» в rectified flow — это условные пути при фиксированной паре (x₀, ε). Маргинальные траектории ODE изогнуты, если не делать reflow.',
      'Раз все они — Эйлер, сравним Эйлера с решателями высокого порядка.',
      figure='ode_step.png', layout='visual',
      question='Why did deterministic DDIM already work with 50 steps?',
      observation='It is Euler in coordinates where D changes slowly along most of the path, so first order is enough.',
      steps=[['Euler step', r'Step from σ to σ′: \(x^{\prime}=D+\tfrac{\sigma^{\prime}}{\sigma}(x-D)\).'],
             ['Same as DDIM', r'Predict \(\hat x_0=D\) and \(\hat\epsilon=(x-D)/\sigma\), then \(x^{\prime}=\hat x_0+\sigma^{\prime}\hat\epsilon\).'],
             ['Flow matching', r'With \(\sigma=t/(1-t)\), Euler in t is the same step.']],
      eq=[r'\mathbf x_{\sigma^{\prime}}=\mathbf x_\sigma+(\sigma^{\prime}-\sigma)\frac{\mathbf x_\sigma-D}{\sigma}=D+\frac{\sigma^{\prime}}{\sigma}\,(\mathbf x_\sigma-D)',
          r'\mathbf x_t=(1-t)\mathbf x_0+t\boldsymbol\epsilon\ \Longrightarrow\ \frac{\mathbf x_t}{1-t}=\mathbf x_0+\frac{t}{1-t}\,\boldsymbol\epsilon,\qquad v=\frac{\mathbf x_t-D}{t}'],
      display_eq=[],
      details='Karras et al. (EDM, App. C.3.1) note that deterministic DDIM is Euler’s method for the ODE in σ, applied to x/√ᾱ with σ = √((1 − ᾱ)/ᾱ); this σ is not DDPM’s β.',
      takeaway='DDIM = flow-matching Euler = first-order Euler on dx/dσ = (x − D)/σ.', refs=['ddim', 'edm', 'rf', 'fm'])

slide('order_grid', 'Error versus calls, and where the calls go', 4,
      'Сказать: Слева: одинаковый начальный шум, почти точное решение ODE (Heun на 1500 шагах) и расстояние до него. На log-log графике наклон — это порядок метода. У Эйлера ошибка падает как 1/NFE, у Heun и DPM-Solver++ 2M — как 1/NFE². При 32–33 вызовах: Эйлер 0.027, Heun 0.013, DPM-Solver++ 0.005. Но при почти равном числе вызовов в самом начале Heun хуже Эйлера в 5–13 раз (7 вызовов против 6: 2.83 и 0.21; 9 против 8: 0.66 и 0.14). Порядок — это асимптотика малого шага. Справа второй рычаг — где стоят шаги. Те же 12 вызовов Эйлера: равномерная по σ сетка тратит почти всё на σ > 5 и даёт ошибку 0.92; логарифмическая — 0.094; Karras с ρ = 7 — 0.081. В десять раз лучше при той же цене. Жёлтая полоса — где точки выбирают моду и траектория поворачивает; хорошая сетка ставит туда больше шагов.\n\n'
      'Показать: Оранжевая кривая выше синей слева; серые точки справа скучены в начале.\n\n'
      'Вопрос: Почему у Heun NFE = 2N − 1, а не 2N?\n\n'
      'Ответ: На последнем шаге в σ = 0 коррекцию не делают: делить на σ = 0 нельзя, и EDM делает там обычный шаг Эйлера.',
      'Можно ли получить второй порядок за один вызов на шаг?',
      figure='ode_order_grid.png', layout='focus', text='Left: distance to the converged ODE solution, same noise, Karras grid. Right: three grids with 12 calls.',
      question='Why does Heun cost 2N − 1 calls for N steps?',
      observation='The last step lands on σ = 0, where the correction would divide by zero; EDM uses a plain Euler step there.',
      eq=[r'\text{global error}=O(h^{p})=O(\mathrm{NFE}^{-p})',
          r'\sigma_i=\Big(\sigma_{\max}^{1/\rho}+\tfrac{i}{N-1}\big(\sigma_{\min}^{1/\rho}-\sigma_{\max}^{1/\rho}\big)\Big)^{\rho},\qquad \rho=7'],
      display_eq=[], details=TOY + ' Reference: Heun with 1500 Karras steps. σ_max = 20, σ_min = 0.004.',
      takeaway='Order wins only with small steps; a good grid can buy more than a better solver.', refs=['edm'])

slide('solver_step', 'What the solver assumes inside a step', 4,
      'Сказать: Перепишем уравнение как dx/dσ = x/σ − D/σ. Линейную часть x/σ можно проинтегрировать точно (вариация постоянных в λ = −log σ), и вся ошибка остаётся в том, как мы приближаем D внутри шага. На графике чёрная кривая — первая координата D вдоль точной траектории, по оси λ; точки — где сэмплер вызывает сеть. Синие горизонтальные отрезки — D считается постоянной на шаге: это ровно DDIM. Оранжевые пунктиры — D продолжается прямой через две последние точки: это DPM-Solver++ 2M. Второй порядок получается из памяти о прошлом вызове, без лишних вызовов. Там, где D меняется плавно, прямая точнее константы. Но в месте излома — когда точка выбирает моду — прямая проскакивает. Это та же причина, по которой высокий порядок плохо ведёт себя на больших шагах и при сильном guidance. Полный вывод — по клавише M.\n\n'
      'Показать: Оранжевый отрезок у излома уходит далеко ниже кривой.\n\n'
      'Если спросят: DPM-Solver исходно писали для ε-предсказания; DPM-Solver++ переписан для x₀ (D), и именно эта версия стабильнее с guidance.',
      'Сведём решатели в одну таблицу.',
      figure='ode_multistep.png', layout='visual',
      text='Write the ODE as linear part + denoiser term; only D needs approximating. λ = −log σ.',
      steps=[['Split the ODE', r'\(dx/d\sigma=x/\sigma-D/\sigma\): the linear part is integrated exactly.'],
             ['D constant', 'First order: this is DDIM.'],
             ['D linear in λ', 'Second order from the previous call: DPM-Solver++ 2M. Overshoots at a sharp bend.']],
      display_eq=[r'\mathbf x_{i+1}=\tfrac{\sigma_{i+1}}{\sigma_i}\mathbf x_i-\big(e^{-h_i}-1\big)\tilde D_i'],
      eq=[r'\frac{d\mathbf x}{d\sigma}=\frac{\mathbf x}{\sigma}-\frac{D(\mathbf x,\sigma)}{\sigma}\ \Longrightarrow\ \mathbf x_{\sigma^{\prime}}=\frac{\sigma^{\prime}}{\sigma}\mathbf x_\sigma+\sigma^{\prime}\int_{\lambda}^{\lambda^{\prime}}e^{\ell}D_\ell\,d\ell,\qquad \lambda=-\log\sigma',
          r'D=\text{const}:\quad \mathbf x_{\sigma^{\prime}}=\frac{\sigma^{\prime}}{\sigma}\mathbf x_\sigma+\Big(1-\frac{\sigma^{\prime}}{\sigma}\Big)D_i\qquad(\text{DDIM})',
          r'\tilde D_i=\Big(1+\frac{1}{2r}\Big)D_i-\frac{1}{2r}D_{i-1},\quad r=\frac{h_{i-1}}{h_i},\quad h_i=\lambda_{i+1}-\lambda_i',
          r'\text{DPM-Solver++ 2M: }\ \mathbf x_{i+1}=\frac{\sigma_{i+1}}{\sigma_i}\mathbf x_i-\big(e^{-h_i}-1\big)\tilde D_i'],
      details='Exponential integrator: variation of constants in λ = −log σ. Multistep (2M) reuses D from the previous step, so it costs one call per step, unlike Heun. ' + TOY,
      takeaway='Multistep solvers buy order with memory, not with extra calls.', refs=['dpm', 'dpmpp'])

slide('solvers', 'Solver families at a glance', 2,
      'Сказать: Сводка. Эйлер/DDIM — один вызов на шаг, первый порядок, очень устойчив. Heun — второй порядок, но два вызова на шаг. DPM-Solver++ 2M — второй порядок за один вызов благодаря памяти. UniPC добавляет корректор, который использует вызов сети в предсказанной (ещё не скорректированной) точке — этот же вызов всё равно нужен следующему шагу, поэтому порядок повышается без лишних вызовов. UniPC — сэмплер по умолчанию в пайплайнах Wan; в других видео-моделях это не так, к этому вернёмся. Ancestral и SDE-варианты добавляют шум. В diffusers это DDIMScheduler, EulerDiscreteScheduler, HeunDiscreteScheduler, DPMSolverMultistepScheduler, UniPCMultistepScheduler и FlowMatchEulerDiscreteScheduler.\n\n'
      'Если спросят: «Karras» в названии сэмплера — это сетка, а не решатель; в diffusers это флаг use_karras_sigmas.',
      'Стоит ли добавлять шум? И что меняет guidance?',
      layout='standard', text='Calls per step and memory decide the real cost, not the order alone.',
      table=[['Sampler', 'Order', 'Calls / step', 'Memory', 'Typical use'],
             ['Euler · DDIM · FM Euler', '1', '1', '—', 'robust, many steps'],
             ['Heun (EDM)', '2', '2', '—', '≥ 30 calls'],
             ['DPM-Solver++ 2M', '2', '1', 'previous D', '10–30 calls, guidance'],
             ['UniPC', '2–3', '1', 'previous outputs', '10–25 calls; default in Wan pipelines'],
             ['Euler ancestral · SDE', '1', '1', 'fresh noise', 'variety, error forgetting']],
      takeaway='Name = solver + grid; the grid is a separate choice.', refs=['edm', 'dpmpp', 'unipc', 'schedulers'])

slide('noise_cfg', 'Noise and guidance change the picture', 4,
      'Сказать: Слева четыре seed, каждый цвет — один seed, размер точки растёт с числом шагов от 10 до 160. С ODE seed остаётся на месте: больше шагов только уточняют ту же точку. С ancestral тот же seed при другом числе шагов попадает на другие моды: шум сохраняет распределение, но не конкретный образец. Справа — guidance с w = 7. Поле D_u + w(D_c − D_u) резко меняется, и решатели высокого порядка страдают сильнее. На 16 вызовах Эйлер даёт 0.059, 2M — 0.10, Heun на 17 — 0.40. 2M обгоняет Эйлера с 24 вызовов (0.016 против 0.021), Heun — только к 49. Авторы DPM-Solver++ делают вывод внутри своего семейства: при большом guidance брать порядок не выше второго и многошаговую схему вместо одношаговой; с Эйлером они это не сравнивают.\n\n'
      'Показать: Разноцветные точки в одной моде у ancestral; оранжевая кривая Heun справа сверху.\n\n'
      'Вопрос: Сколько вызовов сети на самом деле стоит один шаг с CFG?\n\n'
      'Ответ: Два: условный и безусловный (или один батч двойного размера). Поэтому дистилляция guidance — как во FLUX dev и в HunyuanVideo — сразу вдвое удешевляет сэмплирование.\n\n'
      'Если спросят: EDM показывает, что шум может исправлять накопленную ошибку несовершенной модели. С их лучшими моделями стохастический сэмплер помог на ImageNet-64, а на CIFAR-10 лучшим был детерминированный; количество шума подбирают для модели. На практике в CPU-ячейке: при w = 3 2M выигрывает уже с 12 вызовов.',
      'Соберём из этого практический рецепт.',
      figure='ode_noise_cfg.png', layout='focus',
      eq=[r'\mathbf x^{\prime}=\mathbf x+(\sigma_{\downarrow}-\sigma)\frac{\mathbf x-D}{\sigma}+\sigma_{\uparrow}\,\mathbf z,\qquad \sigma_{\uparrow}=\sqrt{\frac{\sigma^{\prime 2}(\sigma^2-\sigma^{\prime 2})}{\sigma^2}},\ \ \sigma_{\downarrow}=\sqrt{\sigma^{\prime 2}-\sigma_{\uparrow}^2}',
          r'D_w(\mathbf x,\sigma)=D_u(\mathbf x,\sigma)+w\,\big(D_c(\mathbf x,\sigma)-D_u(\mathbf x,\sigma)\big)'],
      display_eq=[], details=TOY + ' Guidance: class 1 = three alternate modes; reference: Heun with 3000 steps at w = 7.',
      takeaway='Noise keeps the distribution, not the sample; at w = 7 higher order pays off only from about 24 calls.', refs=['edm', 'cfg', 'dpmpp'])

slide('recipe', 'Choosing a sampler by budget', 2,
      'Сказать: Практический рецепт. Если вызовов много (30 и больше), почти всё сходится: Эйлер или DDIM — простой и устойчивый выбор. В диапазоне 10–25 вызовов выигрывают многошаговые решатели: DPM-Solver++ 2M с Karras-сеткой или UniPC; для flow-моделей — их flow-варианты со сдвигом сетки. При сильном guidance не поднимайте порядок выше второго. Если нужно 1–8 вызовов, никакой решатель не спасёт: нужна дистиллированная модель, как Turbo, Lightning и LCM на прошлом семинаре, или consistency / DMD, о которых будет лекция.\n\n'
      'Сказать: Мост к видео. В видео один вызов обрабатывает десятки тысяч токенов, поэтому каждое из этих решений — бюджет, решатель, сетка и guidance — становится вопросом минут на ролик. Видео-модели принимают ровно эти решения, и мы будем их отмечать.\n\n'
      'Если спросят: Ancestral удобен, когда нужна вариативность при перегенерации, но с ним нельзя «добавить шагов к понравившейся картинке».',
      'Теперь перенесём всё это в видео, где один вызов сети стоит в десятки раз дороже.',
      layout='method_comparison', text='',
      columns=[['≥ 30 calls', [['Solver', 'Euler / DDIM or Heun'], ['Grid', 'Karras or shifted'], ['Why', 'All methods converge; keep it simple']]],
               ['10–25 calls', [['Solver', 'DPM-Solver++ 2M, UniPC'], ['Grid', 'Karras; shift for flow models'], ['Watch', 'High CFG: stay at order ≤ 2']]],
               ['1–8 calls', [['Solver', 'Distilled student'], ['Examples', 'Turbo, Lightning, LCM, DMD'], ['Why', 'Solvers stop helping at this budget']]]],
      takeaway='Budget first, then solver, grid and guidance together — video models make exactly these choices.', refs=['dpmpp', 'unipc', 'edm'])

# =============================================================================== part B · video architectures
slide('video_demo', 'What open video models generate today', 2,
      'Сказать: Прежде чем считать токены, посмотрим, ради чего всё это. Слева — фрагмент демонстрационного ролика Wan 2.1 из официального README: много коротких клипов разных стилей. В центре — HunyuanVideo 1.5: диджей на стадионе ночью. Это более поздняя модель (8.3B, разреженное внимание SSTA, VAE со сжатием 16× по пространству), чем 13B HunyuanVideo, которую мы разберём. Справа — CogVideoX-5B, 6 секунд 720 × 480. Внизу шкала времени: сначала картиночные U-Net с временными слоями, с 2024 года — полные 3D-трансформеры, параллельно — потоковые каузальные модели. Порядок слайдов дальше повторяет эту историю.\n\n'
      'Вопрос: Какой из роликов дороже всего на один вызов денойзера и почему?\n\n'
      'Ответ: Самый длинный при самом высоком разрешении: число токенов растёт как кадры × высота × ширина, а внимание — как квадрат этого числа.\n\n'
      'Показать: Руки и кнопки пульта у диджея — мелкие детали в движении; где ломается физика или анатомия.',
      'Посчитаем, сколько стоит один такой ролик.',
      figures=['videos/wan21_demo.mp4', 'videos/hunyuan15_dj.mp4', 'videos/cogvideox_dog.mp4'],
      figure_labels=['Wan 2.1 (README demo, excerpt)', 'HunyuanVideo 1.5 (later 8.3B model)', 'CogVideoX-5B'],
      strip='diagrams/timeline.png', layout='gallery',
      takeaway='Same ODE as for images, but every call processes a whole clip.', refs=['wan21', 'hunyuan15', 'cogvideo_repo'])

slide('tokens', 'What one video clip costs', 3,
      'Сказать: Схема слева — главная для всей второй части. Текстовый энкодер и декодер VAE работают один раз. В цикле сэмплера работает только трансформер, и он вызывается steps раз, а с CFG — вдвое больше. Wan 2.1 на 480p и 81 кадр — это 21 × 30 × 52 = 32 760 токенов на вызов: в 8 раз больше, чем у FLUX на 1024² (4 096), и в 64 раза больше пар для внимания. 50 шагов × 2 из-за CFG = 100 вызовов. По README Wan 1.3B делает 5 секунд 480p примерно за 260 секунд на одной RTX 4090 при 8.2 ГБ (с выгрузкой модели и T5 на CPU). Справа три рычага, и каждое решение дальше — один из них: меньше токенов (VAE, патчи), меньше шагов (решатель, сдвиг сетки, дистилляция), один вызов на шаг (дистилляция guidance).\n\n'
      'Показать: Кнопки под слайдом открывают график токенов для всех моделей и таблицу времени и памяти Wan по GPU.\n\n'
      'Если спросят: Множитель «64×» относится к числу пар внимания в одном слое; глубина и ширина моделей разные, так что это не отношение FLOPs. У SD 1.5 нет патчей; 64 × 64 — самый детальный уровень U-Net, где стоит self-attention.',
      'Первый рычаг — сжать видео по времени ещё до диффузии.',
      figure='diagrams/call_budget.png', layout='visual',
      steps=[['Tokens per call', 'Wan 2.1, 480p, 81 frames: 21 × 30 × 52 = 32 760 (FLUX at 1024²: 4 096).'],
             ['Calls per clip', '50 steps × 2 with CFG = 100 transformer calls.'],
             ['Wall clock', 'Wan 1.3B, 5 s at 480p: about 260 s and 8.2 GB on one RTX 4090.']],
      display_eq=[],
      eq=[r'N=\Big(1+\frac{F-1}{4}\Big)\cdot\frac{H}{16}\cdot\frac{W}{16}\quad(\text{VAE }4\times8\times8,\ \text{patch }1\times2\times2)',
          r'\text{Wan 2.1, }832\times480,\ F=81:\quad N=21\cdot30\cdot52=32\,760'],
      details='Attention cost per layer grows as N². Token counts are arithmetic from the published VAE and patch sizes; time and memory are from the Wan 2.1 README (model offloading, T5 on CPU).',
      extras=[['tokens.png', 'Tokens per model'], ['papers/wan_comp_effic.jpg', 'Wan time and memory']],
      takeaway='Clip cost = tokens per call × calls per clip; every design below reduces one of them.', refs=['wan', 'wan21'])

slide('vae3d', 'Causal 3D VAE: compress time as well', 3,
      'Сказать: Это оригинальная схема Wan-VAE. Видео-VAE сжимает не только пространство (8 × 8), но и время (в 4 раза): голубые блоки уменьшают только пространство, оранжевые — пространство и время. Важная деталь — каузальность: свёртки по времени смотрят только на текущий и прошлые кадры. Поэтому первый кадр кодируется отдельно, а дальше каждые 4 кадра дают один латентный кадр: 1 + T кадров → 1 + T/4 латентов. Отсюда «странные» числа кадров вроде 81 и 129. Бонус каузальности: картинка — это видео из одного кадра, и одна модель учится на картинках и на видео. Степень сжатия — компромисс: Wan, HunyuanVideo и CogVideoX сжимают в 48 раз, LTX-Video — в 192 раза, зато теряет детали (вернёмся к этому).\n\n'
      'Показать: Размерности под схемой: [1 + T, H, W, 3] → [1 + T/4, H/8, W/8, C].\n\n'
      'Если спросят: Длинное видео не помещается в память целиком, поэтому Wan-VAE кодирует его кусками и кэширует признаки причинных свёрток с границы предыдущего куска (feature cache, рис. 6 статьи Wan). Ошибки VAE видны как мерцание деталей между кадрами; поэтому качество видео-VAE — отдельная большая часть статей Wan и HunyuanVideo.',
      'Латент нужно превратить в последовательность токенов.',
      figure='papers/wan_vae.png', caption='Original figure: Wan Team 2025, Fig. 5 (Wan-VAE)', layout='wide',
      steps=[['Causal in time', 'Each latent frame sees only current and past frames.'],
             ['1 + T → 1 + T/4', 'Frame 0 alone, then groups of four: 81 frames → 21 latents.'],
             ['Compression', 'Wan, HunyuanVideo, CogVideoX: 4 × 8 × 8, 16 ch (1 : 48). LTX-Video: 8 × 32 × 32, 128 ch (1 : 192).']],
      takeaway='Frame counts like 81 and 129 come from 1 + 4k; an image is a one-frame video.', refs=['wan', 'hunyuan', 'cogvideox', 'ltx'])

slide('spacetime', 'Spacetime patches and 3D RoPE', 2,
      'Сказать: Рисунок из технического отчёта Sora: энкодер сжимает видео в латентный куб, куб режется на пространственно-временные патчи, и патчи вытягиваются в одну последовательность — как в DiT для картинок, только с осью времени. Пройдём размерности на Wan 1.3B: видео 81 × 480 × 832 × 3, после VAE 21 × 60 × 104 × 16, патчи 1 × 2 × 2 дают 21 × 30 × 52 = 32 760 токенов по 64 числа, линейный слой поднимает их до ширины 1536. Чтобы внимание знало, где токен, используется 3D RoPE: каналы каждой головы делятся на три группы, которые поворачиваются по индексу кадра, строки и столбца. В коде Wan (rope_apply) голова 128 делится как 44 / 42 / 42; у HunyuanVideo — (16, 56, 56). Скалярное произведение q·k тогда зависит только от сдвигов Δf, Δh, Δw — это позиционные ID из FLUX и Kontext плюс ось времени.\n\n'
      'Если спросят: Относительность позиции позволяет генерировать видео другой длины и разрешения, чем при обучении, хотя качество вне диапазона обучения падает; CogVideoX показывает это отдельным экспериментом.',
      'Кто с кем общается в этой последовательности? Первые видео-модели отвечали на это дёшево.',
      figure='papers/sora_patches.png', caption='Original figure: OpenAI 2024, Sora technical report', layout='wide',
      steps=[['Compress', '81 × 480 × 832 × 3 → VAE → 21 × 60 × 104 × 16.'],
             ['Patchify', '1 × 2 × 2 patches: 32 760 tokens of 64 numbers → width 1536.'],
             ['3D RoPE', 'Head channels split into frame, row and column groups.']],
      takeaway='A video is one long token sequence with (f, h, w) positions.', refs=['sora', 'wan', 'wancode', 'hunyuan', 'rope'])

slide('videoldm', 'First recipe: insert temporal layers into an image model', 3,
      'Сказать: Первые латентные видео-модели не учились с нуля. Video LDM берёт готовую картиночную модель (Stable Diffusion), замораживает её пространственные слои θ и вставляет между ними временные слои φ: 3D-свёртки и временное внимание. Кадры живут в батче (b·t), а временной слой переставляет оси, чтобы смотреть вдоль времени в каждой пространственной позиции. Выход смешивается с обученным коэффициентом α: в начале обучения модель — это исходная картиночная. Сэмплирование — сэмплером DDIM (в статье чаще стохастический вариант, η = 1) в несколько стадий: ключевые кадры, затем интерполяция между ними, декодирование и, опционально, повышение разрешения.\n\n'
      'Показать: Перестановки осей «(b t) c h w → (b h w) t c» в зелёных блоках.\n\n'
      'Если спросят: Stable Video Diffusion берёт ту же архитектуру, но дообучает все слои, включая пространственные, и главное внимание уделяет отбору данных. Это факторизация: внимание либо внутри кадра, либо вдоль времени в одной позиции; почему это ограничение — через два слайда.',
      'Ещё радикальнее: обучать только временной модуль и подключать его к любой картиночной модели.',
      figure='papers/videoldm_block.png', caption='Original figure: Blattmann et al. 2023, Fig. 4 (Video LDM)', layout='visual',
      steps=[['Frozen θ', 'Spatial layers of a pretrained image LDM.'],
             ['Trainable φ, mixed with α', 'Temporal conv and attention; training starts from the image model.'],
             ['Sampling', 'DDIM: key frames → interpolation → decode → optional upsampler.']],
      takeaway='Factorised video models reuse image models and add time.', refs=['videoldm', 'svd'])

slide('animatediff', 'AnimateDiff: a plug-in motion module', 2,
      'Сказать: AnimateDiff доводит идею до конца. Картиночные слои Stable Diffusion 1.5 заморожены. Сначала учат небольшой domain adapter, который впитывает артефакты видеокадров. Затем учат motion module — временной трансформер с позиционным кодированием, выходная проекция которого инициализирована нулём, так что в начале модуль ничего не меняет. В конце, опционально, MotionLoRA подстраивает движение под 20–50 роликов. Главное: на генерации domain adapter выкидывают, а motion module подключают к любой персонализированной модели того же базового SD — DreamBooth или LoRA с прошлых семинаров оживают без дообучения. Сэмплер — обычный сэмплер SD.\n\n'
      'Показать: Легенда справа: серое заморожено, цветное обучается на разных стадиях.',
      'Чего факторизованное внимание не может, и почему современные модели от него отказались?',
      figure='papers/animatediff_train.png', caption='Original figure: Guo et al. 2023, Fig. 3 (AnimateDiff training)', layout='wide',
      steps=[['Domain adapter', 'Absorbs video-frame artefacts; dropped at inference.'],
             ['Motion module', 'Temporal transformer, zero-initialised output.'],
             ['MotionLoRA', 'Optional: new camera motions from a few clips.']],
      takeaway='Motion can be learned once and plugged into many image models.', refs=['animatediff'])

slide('attention', 'Factorised or full 3D attention?', 3,
      'Сказать: Слева матрицы показывают, какие пары токенов разрешены: 4 латентных кадра по 6 токенов. Video LDM, AnimateDiff и SVD используют первые две маски по очереди: пространственное внимание внутри кадра и временное — по одной позиции через кадры. Это дёшево и позволяет дообучать картиночную модель. Современные модели — CogVideoX, HunyuanVideo, Wan — используют полное 3D-внимание: каждый токен видит все. Цена: пар в T раз больше, чем у покадрового внимания; для Wan на 480p это 21×. Последняя матрица — кадрово-каузальная маска, к ней вернёмся в потоковом видео. Справа рисунок из CogVideoX — готовый ответ на вопрос.\n\n'
      'Вопрос: Что не может выразить факторизованное внимание за один слой?\n\n'
      'Ответ: Связь между разными позициями в разных кадрах — например, голова человека, которая сдвинулась. Временное внимание сравнивает только одну и ту же позицию, и движение приходится передавать неявно через несколько слоёв. Авторы CogVideoX называют раздельное 2D + 1D внимание нестабильным при большом движении.',
      'Посмотрим, как устроена полная 3D-модель на примере Wan.',
      figures=['attention_masks.png', 'papers/cogvideox_attention.jpg'],
      figure_labels=['Which pairs may attend (4 frames × 6 tokens)', 'CogVideoX, Fig. 5: separated attention and large motion'],
      layout='gallery',
      question='What can a single factorised layer not express?',
      observation='A link between different positions in different frames, such as a head that moved: motion must be passed implicitly across layers.',
      takeaway='Full 3D attention links any two tokens in one layer, at T× the pairs (21× for Wan at 480p).', refs=['videoldm', 'animatediff', 'cogvideox', 'wan'])

slide('wan_arch', 'Wan 2.1: the whole model', 3,
      'Сказать: Оригинальная схема Wan. Видео кодируется Wan-VAE в латент, к нему добавляется шум. N блоков DiT предсказывают velocity — модель обучена flow matching (rectified flow) с t из logit-normal распределения, то есть ровно той ODE, которую мы решали в первой части. Текст кодирует umT5 (многоязычный T5), и он входит в каждый блок через cross-attention. Время t подаётся отдельно. В конце Wan-VAE декодирует латент обратно в кадры. Две открытые модели: 1.3B (30 блоков, ширина 1536) и 14B (40 блоков, ширина 5120). Сэмплирование в diffusers: UniPC, 50 шагов, CFG 5, flow_shift 3 на 480p и 5 на 720p.\n\n'
      'Показать: Пунктирная рамка «Diffusion Process» — это то, что повторяется на каждом шаге сэмплера; VAE и umT5 работают один раз.\n\n'
      'Если спросят: Официальный README для T2V 1.3B советует другое: sample_shift 8–12 и guidance 6. Значения сдвига эмпирические и зависят от реализации.',
      'Заглянем внутрь одного блока.',
      figure='papers/wan_arch.png', caption='Original figure: Wan Team 2025, Fig. 9', layout='wide',
      steps=[['Run once', 'Wan-VAE and umT5: encoder before, decoder after the loop.'],
             ['Run every step', r'30 or 40 DiT blocks predict the velocity \(v(x_t,t,c)\).'],
             ['Train and sample', 'Flow matching, logit-normal t. UniPC, 50 steps, CFG 5.']],
      takeaway='Only the DiT runs inside the sampling loop.', refs=['wan', 'wan21', 'wandiff'])

slide('wan_block', 'Inside a Wan block', 3,
      'Сказать: Блок Wan простой. Self-attention по всем видео-токенам с 3D RoPE. Затем cross-attention: запросы из видео (V-tokens), ключи и значения — токены текста (T-tokens); текст не входит в общую последовательность, в отличие от MMDiT во FLUX и HunyuanVideo. Затем FFN. Время t превращается одной общей MLP в шесть векторов модуляции: (shift, scale, gate) для self-attention и столько же для FFN. Cross-attention временем не модулируется. MLP общая для всех блоков, а каждый блок добавляет к её выходу свой обучаемый набор смещений. В коде это одна строка: (modulation + e).chunk(6). Это adaLN из DiT: время меняет нормировку, а не добавляется к токенам.\n\n'
      'Показать: Стрелка от MLP времени входит в блок сбоку; T-tokens входят только в cross-attention.\n\n'
      'Если спросят: По статье общая MLP экономит около 25% параметров по сравнению с отдельной MLP модуляции в каждом блоке, без потери качества (абляция в разделе 4.7 статьи Wan).',
      'Как такую модель обучают?',
      figure='papers/wan_block.png', caption='Original figure: Wan Team 2025, Fig. 10', layout='portrait',
      steps=[['Self-attention', 'All video tokens, full 3D, with 3D RoPE.'],
             ['Cross-attention', 'Video queries; umT5 text as keys and values.'],
             ['Time modulation', 'Shared MLP → 6 vectors: (shift, scale, gate) for self-attention and for the FFN; each block adds a learned bias.']],
      eq=[r'\mathrm{adaLN}(\mathbf h)=\big(1+\gamma(t)\big)\odot\mathrm{LN}(\mathbf h)+\beta(t)',
          r'\mathbf h\leftarrow\mathbf h+\alpha(t)\odot F\big(\mathrm{adaLN}(\mathbf h)\big)'],
      takeaway='Wan: full 3D self-attention + text cross-attention + adaLN time.', refs=['wan', 'wancode'])

slide('train_recipe', 'One training recipe: images first, then video', 3,
      'Сказать: Как обучают такие модели — почти одинаково. VAE и текстовый энкодер заморожены, учится только трансформер. Потеря — flow matching: зашумляем латент по прямой x_t = (1 − t)x₀ + tε и учим предсказывать скорость ε − x₀; t берут из logit-normal распределения, чтобы чаще учиться на средних уровнях шума. Главное — расписание данных. У Wan 2.1: сначала текст-в-картинку на 256 px, затем совместно картинки и 5-секундные видео на 192 px, затем 480 px и 720 px. Картинки дешёвые и учат композиции и текстовому соответствию, видео — движению; каузальный VAE позволяет одной модели видеть и то и другое. HunyuanVideo делает то же: сначала картинки, затем картинки вместе с видео с ростом разрешения и длины, в конце дообучение на отобранных роликах. CogVideoX кладёт в один батч картинки и ролики разной длины (Frame Pack, кнопка под слайдом). Контраст — Video LDM и AnimateDiff: они замораживают готовую картиночную модель и учат только временные слои.\n\n'
      'Если спросят: В статье Wan эта схема описана для 14B; 1.3B обучается похожим образом.',
      'Обученную модель можно дообучить на новую задачу, не трогая сэмплер. Пример — image-to-video.',
      figure='diagrams/train_recipe.png', caption='Our schematic after the Wan 2.1, HunyuanVideo and CogVideoX papers', layout='wide',
      steps=[['Frozen', 'VAE and text encoder; only the DiT is trained.'],
             ['Curriculum', 'Images at 256 px → images + video at 192, 480, 720 px.'],
             ['Mixed batches', 'CogVideoX packs images and clips of different lengths together.']],
      extras=[['papers/cogvideox_framepack.jpg', 'CogVideoX Fig. 6: Frame Pack']],
      takeaway='An image is a one-frame video: the causal VAE lets one model learn from both.', refs=['wan', 'hunyuan', 'cogvideox', 'videoldm'])

slide('i2v', 'Image-to-video: condition on the first frame', 2,
      'Сказать: Для image-to-video Wan не меняет блоки. Первый кадр плюс нулевые кадры кодируется тем же VAE в латент, к нему добавляется маска «какие кадры даны», и всё это конкатенируется с шумным латентом по каналам: 16 + 16 + 4 = 36. Дополнительно CLIP-признаки картинки идут через отдельное (decoupled) cross-attention рядом с текстом. Первый кадр модель видит как чистое свидетельство, а движение достраивает сама. Это ещё одна стадия дообучения той же модели; сэмплер не меняется.\n\n'
      'Если спросят: Маска на 4 канала потому, что один латентный кадр соответствует четырём пиксельным; маска 81 кадра укладывается в 4 × 21.',
      'Wan — один из вариантов. Посмотрим, как сделали другие крупные модели.',
      figure='papers/wan_i2v.png', caption='Original figure: Wan Team 2025, Fig. 18', layout='wide',
      steps=[['Concatenate', 'Noisy latent + first-frame latent + mask: 36 channels.'],
             ['Image tokens', 'CLIP features via decoupled cross-attention.'],
             ['Same sampler', 'Only the input changes; the ODE does not.']],
      takeaway='Conditioning changes the inputs, not the sampler.', refs=['wan'])

slide('hunyuan', 'HunyuanVideo: one 13B model, text as tokens', 3,
      'Сказать: Общая схема HunyuanVideo (13B) — тот же скелет: каузальный 3D VAE, шум, трансформер, декодер. Отличие — как входит текст: его кодирует мультимодальная LLM, и текстовые токены (зелёные) идут в трансформер вместе с видео-токенами (оранжевые). Внутри трансформер устроен как FLUX: первые 20 блоков двухпотоковые — у текста и видео свои нормировки, модуляции и MLP, но внимание общее по склеенной последовательности; следующие 40 блоков однопотоковые — один обычный трансформер. Время и pooled-признаки CLIP-L складываются в вектор модуляции. Обучение — flow matching: сначала картинки, затем картинки вместе с видео. Сэмплер — Эйлер первого порядка, 50 шагов, сдвиг 7; guidance дистиллирован в модель, поэтому на шаг нужен один вызов, а не два (авторы сообщают ускорение около 1.9×).\n\n'
      'Показать: Кнопки под слайдом: рисунок 8 (блоки) и рисунок 9 (LLM вместо T5).\n\n'
      'Если спросят: LLM лучше понимает длинные описания, но её внимание каузальное, поэтому поверх стоит небольшой двунаправленный token refiner.',
      'Ещё один вариант — CogVideoX: одна последовательность с самого начала.',
      figure='papers/hunyuan_overview.png', caption='Original figure: Kong et al. 2024, Fig. 5', layout='wide',
      steps=[['Dual → single stream', '20 blocks with separate text and video weights, then 40 shared blocks.'],
             ['Text', 'MLLM tokens join the attention; pooled CLIP-L and time modulate.'],
             ['Train and sample', 'Flow matching. Euler, 50 steps, shift 7, guidance distilled.']],
      extras=[['papers/hunyuan_backbone.png', 'Fig. 8: backbone and blocks'], ['papers/hunyuan_text.png', 'Fig. 9: MLLM text encoder']],
      takeaway='MMDiT for video: separate weights first, then one shared stream.', refs=['hunyuan'])

slide('cogvideox', 'CogVideoX: one sequence and expert AdaLN', 2,
      'Сказать: CogVideoX склеивает текстовые и видео-токены в одну последовательность и делает полное 3D-внимание по ней — без двухпотоковой стадии. Но статистики текста и видео очень разные, поэтому у них разные модуляции: Text Expert AdaLN и Vision Expert AdaLN, обе управляются временем t. Остальные веса общие. Внизу — 3D causal VAE (4 × 8 × 8) и T5 как текстовый энкодер. Важное отличие в обучении: CogVideoX — диффузионная модель с v-предсказанием и нулевым конечным SNR, а не flow matching. В diffusers она сэмплируется своим DDIM-планировщиком, 50 шагов, CFG 6. 5B-модель — 42 блока ширины 3072; открытая 1.0 генерирует 49 кадров 720 × 480.\n\n'
      'Показать: Розовые кружки γ, α, β слева для текста и справа для видео.',
      'Сравним три способа ввести текст рядом.',
      figure='papers/cogvideox_arch.png', caption='Original figure: Yang et al. 2024, Fig. 3', layout='portrait',
      steps=[['One sequence', 'Text and video tokens concatenated; 3D full attention.'],
             ['Expert AdaLN', 'Separate time modulation for text and vision; other weights shared.'],
             ['Training', 'v-prediction with zero terminal SNR: a diffusion model, not flow matching.']],
      takeaway='Shared weights, separate normalisation per modality.', refs=['cogvideox', 'cogdiff'])

slide('text_paths', 'Three ways text enters the model', 2,
      'Сказать: Соберём три варианта на одной схеме. Wan: последовательность — только N видео-токенов; текст приходит сбоку как ключи и значения cross-attention и сам не обновляется. Это дёшево: длина последовательности не растёт. CogVideoX: текст и видео — одна последовательность длины L + N, веса общие, отличаются только AdaLN. HunyuanVideo: тоже L + N, но первые 20 блоков у текста и видео свои веса, а потом 40 общих — как FLUX. Joint attention даёт тексту меняться вместе с видео, но добавляет L токенов в каждое внимание и веса на текст. LTX-Video, как и Wan, использует cross-attention — авторы пишут, что у них это работало лучше MMDiT.\n\n'
      'Вопрос: Почему цена добавления L текстовых токенов в видео-модели невелика, а в картиночной заметна?\n\n'
      'Ответ: L — сотни токенов, N в видео — десятки тысяч, так что L + N ≈ N. В картинке на 4 096 токенов 512 текстовых — уже заметная доля.',
      'Последний вариант — радикально уменьшить N.',
      figure='diagrams/text_paths.png', caption='Our schematic after the Wan 2.1, CogVideoX and HunyuanVideo papers', layout='wide',
      steps=[['Cross-attention (Wan)', 'Sequence stays N; text is never updated.'],
             ['One sequence (CogVideoX)', 'L + N tokens; text and video share weights.'],
             ['Dual → single (Hunyuan)', 'Own weights first, then shared, like FLUX.']],
      takeaway='Joint attention lets text adapt to the video; cross-attention is cheaper and simpler.', refs=['wan', 'cogvideox', 'hunyuan', 'ltx'])

slide('ltx', 'LTX-Video: compress harder, denoise in the decoder', 2,
      'Сказать: LTX-Video сжимает видео в 32 × 32 × 8 раз со 128 каналами — 1:192 — и переносит патчификацию в VAE, поэтому трансформер работает с патчами 1 × 1 × 1. 121 кадр 768 × 512 — это 16 × 16 × 24 = 6 144 токена, в 5 раз меньше, чем у Wan на 480p. Цена — VAE теряет мелкие детали. Решение на схеме: последний шаг денойзинга делает не трансформер, а декодер VAE — он обучен как денойзер для малых уровней шума и сам восстанавливает пиксельные детали. Трансформер — 28 блоков, 1.9B параметров, rectified flow, текст T5 через cross-attention. В статье скорость указана для 20 шагов — быстрее реального времени на H100; в diffusers по умолчанию 50 шагов и CFG 3.\n\n'
      'Если спросят: Это пример того, как граница между VAE и денойзером размывается: декодер обучен как условная диффузионная модель на последнем шаге.',
      'Сведём все модели в одну таблицу.',
      figure='papers/ltx_pipeline.png', caption='Original figure: HaCohen et al. 2024, Fig. 2', layout='wide',
      steps=[['32 × 32 × 8 VAE', '128 channels: 6 144 tokens for 121 frames at 768 × 512.'],
             ['Text', 'T5 via cross-attention: the authors found it better than MMDiT.'],
             ['Latent → pixels', 'The decoder is trained as a denoiser and performs the last step.']],
      takeaway='Fewer tokens via the VAE; the decoder recovers the detail.', refs=['ltx', 'ltxdiff'])

slide('model_table', 'Same skeleton, three choices', 3,
      'Сказать: Все модели — один скелет: каузальный 3D VAE, трансформер по видео-токенам, декодер VAE. Различаются тремя выборами: как сжимают видео (это задаёт число токенов), как токены видят друг друга (факторизованное или полное внимание) и как входит текст (cross-attention или одна последовательность). Читайте по столбцам. Строка LTX с её 1:192 — повод спросить: что ещё меняет число токенов? Оказывается, и сетку сэмплера.\n\n'
      'Сказать: Мост. Мы сократили токены и вызовы архитектурой; теперь вернёмся к сэмплеру из первой части.',
      'Что число токенов меняет в сетке времени?',
      layout='standard', text='Every model: causal 3D VAE → transformer over video tokens → VAE decoder.',
      table=[['Model', 'VAE (t × h × w, ch)', 'Text enters via', 'Video attention', 'Size'],
             ['Video LDM, AnimateDiff · 2023', 'image VAE, per frame', 'CLIP · cross-attention', 'spatial + temporal', 'SD U-Net'],
             ['CogVideoX-5B · 2024', '4 × 8 × 8, 16', 'T5 · one sequence', 'full 3D', '42 × 3072'],
             ['HunyuanVideo · 2024', '4 × 8 × 8, 16', 'MLLM · one sequence', 'full 3D, dual → single', '13B'],
             ['LTX-Video · 2024', '8 × 32 × 32, 128', 'T5 · cross-attention', 'full 3D', '1.9B'],
             ['Wan 2.1 · 2025', '4 × 8 × 8, 16', 'umT5 · cross-attention', 'full 3D', '1.3B, 14B']],
      takeaway='Compression sets the token count; attention and text injection set what each token can see.',
      refs=['videoldm', 'cogvideox', 'hunyuan', 'ltx', 'wan'])

slide('shift', 'Why more tokens need a shifted time grid', 3,
      'Сказать: При одном и том же t большая картинка «менее шумная», чем маленькая. Причина в избыточности: соседние пиксели почти одинаковы, и при усреднении до грубой сетки шум сокращается. Слева SNR после усреднения до 256²: кривые для 512² и 1024² выше. Чтобы на грубом масштабе было то же отношение сигнал/шум, нужно взять большее t. Из условия равенства получается формула сдвига из SD3 с α = √(m/n) (формулы — по клавише M). Справа после сдвига кривые совпадают. В видео токенов ещё больше, и есть временная избыточность, поэтому сдвиг больше. На практике α подбирают на глаз: SD3 — 3 на 1024², Wan — 3 и 5, HunyuanVideo — 7, а при числе шагов меньше 20 — 17.\n\n'
      'Показать: Справа три кривые лежат друг на друге.\n\n'
      'Если спросят: SD3 выводит ту же формулу через неопределённость оценки постоянной картинки и затем подбирает α вручную (α = 3 на 1024²).',
      'Как сдвиг выглядит в сетке сэмплера?',
      figure='shift_snr.png', layout='focus',
      text='In practice α is tuned by eye: SD3 uses 3.0 at 1024², Wan 3 and 5, HunyuanVideo 7 (17 below 20 steps).',
      display_eq=[],
      eq=[r'\mathrm{SNR}_{\text{coarse}}(t)=\frac{(1-t)^2}{t^2}\cdot\frac{m}{n}\ \ \Rightarrow\ \ \frac{t_m}{1-t_m}=\sqrt{\frac{m}{n}}\,\frac{t_n}{1-t_n}',
          r't_m=\frac{\alpha\,t_n}{1+(\alpha-1)\,t_n},\qquad \alpha=\sqrt{m/n}'],
      details='Computed in closed form: average-pooling k × k independent noise divides its variance by k² = m/n while a smooth signal is preserved. SD3 (Section 5.3.2, Eq. 23) reaches the same formula by matching the uncertainty of estimating a constant image, notes that this assumption is crude, and tunes α by hand (α = 3 at 1024²).',
      takeaway='Shift keeps the coarse-scale SNR schedule fixed as N grows.', refs=['sd3', 'hunyuan', 'wandiff'])

slide('shift_grid', 'The shift in the sampler grid', 2,
      'Сказать: В сэмплере сдвиг — это преобразование сетки. Справа наш график: при α = 1 шаги равномерны по t; при α = 3 и 5 больше шагов приходится на шумную часть, где формируются композиция и движение. При α = 5 из 50 шагов 18 приходятся на t > 0.9, при α = 1 — только 5. Слева тот же приём в статье HunyuanVideo: при 10 шагах они берут сдвиг 17, при 50 — 7; чем меньше шагов, тем сильнее сдвиг. В diffusers для Wan 2.1 рекомендуют flow_shift около 3 для 480p и 5 для 720p — отношение близко к √(m/n) ≈ 1.5.\n\n'
      'Если спросят: Слишком большой сдвиг даёт мало шагов на детали — видео становится мыльным; слишком маленький — ломается композиция и движение. В практике мы проверим, что на двумерной игрушке сдвиг вредит: у неё нет избыточности.',
      'Какие ещё решения о сэмплере принимают авторы видео-моделей?',
      figures=['papers/hunyuan_shift.png', 'shift_schedule.png'],
      figure_labels=['HunyuanVideo, Fig. 11a: shift 17 for 10 steps, 7 for 50', 'Our grids: α = 1, 3, 5 with 30 steps'],
      layout='gallery',
      text='A shift moves steps toward noise, where layout and motion are decided; fewer steps need a larger shift.',
      takeaway='Shift and step count must be chosen together.', refs=['hunyuan', 'wandiff', 'sd3'])

slide('video_sampling', 'How video models are sampled', 2,
      'Сказать: Вернём таблицу решателей в мир видео. CogVideoX — диффузионная модель с v-предсказанием, в diffusers свой DDIM, 50 шагов, CFG 6. HunyuanVideo — Эйлер, 50 шагов, сдвиг 7, а guidance дистиллирован: один вызов на шаг. Wan 2.1 — UniPC, 50 шагов, CFG 5, сдвиг 3–5. LTX-Video — Эйлер; в статье 20 шагов, в diffusers по умолчанию 50 и CFG 3. Порядок решателя почти везде первый или второй: в видео сначала экономят на guidance и сетке.\n\n'
      'Вопрос: Сколько вызовов трансформера стоит один ролик Wan и один ролик HunyuanVideo?\n\n'
      'Ответ: Wan: 50 шагов × 2 из-за CFG = 100. HunyuanVideo: 50, потому что guidance дистиллирован в модель — авторы сообщают ускорение около 1.9×.',
      'Wan 2.2 добавил ещё один рычаг: разные сети для разных уровней шума.',
      layout='standard', text='Defaults from the papers and the diffusers pipelines.',
      table=[['Model', 'Trained as', 'Solver', 'Steps', 'Guidance', 'Shift'],
             ['CogVideoX', 'v-prediction', 'DDIM', '50', 'CFG 6', '—'],
             ['HunyuanVideo', 'flow matching', 'Euler', '50', 'distilled: 1 call', '7 (17 below 20 steps)'],
             ['Wan 2.1', 'flow matching', 'UniPC', '50', 'CFG 5: 2 calls', '3 at 480p, 5 at 720p'],
             ['LTX-Video', 'rectified flow', 'Euler', '20–50', 'CFG 3: 2 calls', 'grows with tokens']],
      question='How many transformer calls does one Wan clip cost, and one HunyuanVideo clip?',
      observation='Wan: 50 steps × 2 for CFG = 100. HunyuanVideo: 50, because guidance is distilled into the model (about 1.9× faster).',
      takeaway='In video the first saving is guidance, then the grid; solver order comes last.', refs=['hunyuan', 'cogdiff', 'wandiff', 'ltxdiff'])

slide('wan22', 'Wan 2.2: experts for high and low noise', 2,
      'Сказать: В Wan 2.2 A14B две сети по 14 миллиардов параметров. На ранних шагах работает эксперт для высокого шума — композиция и движение, на поздних — эксперт для низкого шума — детали. Момент переключения задан через SNR. На оси графика — логарифм SNR: он равен нулю при t = T/2 и минимален при t = T. Порог t_moe стоит там, где log-SNR равен половине минимума; при большем t работает эксперт высокого шума, при меньшем — низкого. Всего 27B параметров, но на каждом вызове работает один эксперт, поэтому шаг стоит как у 14B. В diffusers порог задаётся boundary_ratio: 0.875 для T2V и 0.9 для I2V. Идея экспертов по уровням шума — из eDiff-I; похожа на базу и refiner в SDXL, только внутри одного цикла сэмплирования.\n\n'
      'Показать: Кнопки под слайдом: схема MoE и кривые валидационной потери (MoE ниже Wan 2.1 и вариантов с одним заменённым экспертом).\n\n'
      'Если спросят: MoE только у моделей A14B; TI2V-5B — обычная плотная модель с более сильным VAE (4 × 16 × 16).',
      'Последняя тема: как генерировать видео потоком, а не целым клипом.',
      figure='papers/wan22_snr.png', caption='Original figure: Wan 2.2 README (SNR switch point)', layout='portrait',
      steps=[['High-noise expert', 'Early steps: layout and motion.'],
             ['Low-noise expert', 'Late steps: detail. Switch where log-SNR reaches half of its minimum.'],
             ['Cost per call', 'One 14B expert active, 27B in total.']],
      extras=[['papers/wan22_moe.png', 'MoE architecture'], ['papers/wan22_loss.png', 'Validation loss']],
      takeaway='Different noise levels can use different networks at the same cost per call.', refs=['wan22', 'ediffi'])

# =============================================================================== part C · streaming video
slide('stream_why', 'Why a bidirectional model cannot stream', 2,
      'Сказать: Все модели до сих пор генерировали клип целиком: каждый кадр смотрит на все кадры, поэтому ничего нельзя показать, пока не закончены все 50 шагов. Сверху рисунок из CausVid: двунаправленному учителю нужно 219 секунд на 128 кадров, и всё это время пользователь ждёт. Каузальный студент показывает первый кадр через 1.3 секунды и дальше генерирует 9.4 кадра в секунду. Снизу наша схема, что для этого нужно. Первое — каузальность: кусок видео смотрит только на прошлое, поэтому ключи и значения прошлых кусков можно хранить в KV-кэше и не пересчитывать (кадрово-каузальная маска со слайда про внимание). Второе — мало шагов: 4 на кусок вместо 50 на весь клип.\n\n'
      'Показать: Красная черта в конце верхней полосы и зелёная — после первого куска.',
      'Как получить такую модель из двунаправленного учителя?',
      figures=['papers/causvid_teaser.jpg', 'diagrams/stream_timeline.png'],
      figure_labels=['CausVid, Fig. 1: 219 s versus 1.3 s to the first frame', 'Causal chunks with a KV cache (our schematic)'],
      layout='paper_rows',
      extras=[['papers/causvid_causal.jpg', 'CausVid Fig. 5: causal attention']],
      takeaway='Streaming needs two things: no look-ahead and very few steps.', refs=['causvid'])

slide('causvid', 'CausVid: a causal few-step student', 3,
      'Сказать: CausVid берёт двунаправленную модель учителем и учит каузального студента в два этапа. Верхняя полоса — инициализация: учитель решает ODE, и студент регрессией учится повторять результат; у разных кадров при этом разный уровень шума. Нижняя полоса — дистилляция через DMD. DMD — дистилляция через сопоставление распределений; подробно она будет на лекции, здесь нужна одна мысль. Студент генерирует ролик, мы его зашумляем и спрашиваем две диффузионные модели, куда его сдвинуть: замороженный учитель знает score настоящих данных, вторая модель, дообучаемая на выходах студента, — score его сэмплов. Разность двух score — направление, в котором распределение студента приближается к данным. Парный настоящий ролик не нужен. Асимметрия: учитель двунаправленный, студент каузальный. Итог — 4 шага на кусок (в статье кусок — 5 латентных кадров; в открытом коде на основе Wan — 3), 9.4 кадра в секунду и 1.3 секунды до первого кадра на H100.\n\n'
      'Показать: Кнопка под слайдом открывает схему DMD из исходной статьи.\n\n'
      'Вопрос: Что нужно в архитектуре, чтобы прошлые кадры можно было не пересчитывать?\n\n'
      'Ответ: Кадрово-каузальное внимание — последняя матрица на слайде про внимание. Тогда ключи и значения прошлых кадров хранятся в KV-кэше.',
      'Остаётся проблема: на обучении студент видит одно, на генерации — другое. Посмотрим, к чему это приводит.',
      figure='papers/causvid_method.png', caption='Original figure: Yin et al. 2024, Fig. 6 (CausVid)', layout='portrait',
      steps=[['Initialise', 'Regress the teacher’s ODE outputs; every chunk has its own noise level.'],
             ['Distil (DMD)', 'Two diffusion models score the noised student sample: one knows real data, one the student. Their difference is the gradient.'],
             ['Result', '4 steps per chunk; 9.4 FPS and 1.3 s to the first frame.']],
      extras=[['papers/dmd_overview.png', 'DMD Fig. 2: distribution matching']],
      takeaway='Distillation removes both the steps and the look-ahead.', refs=['causvid', 'dmd'])

slide('drift', 'Autoregressive rollouts drift', 2,
      'Сказать: Видео из проекта Diffusion Forcing: модель продолжает видео Minecraft кадр за кадром, далеко за пределы длины обучения. Нижняя строка — teacher forcing: модель училась предсказывать следующий кадр по настоящим прошлым кадрам, а на генерации видит свои, с ошибками. Ошибки накапливаются, и через несколько секунд видео превращается в шум. Средняя строка — обычная диффузия по всей последовательности, для сравнения. Верхняя — Diffusion Forcing с независимым шумом по кадрам, она держится дольше.\n\n'
      'Вопрос: Почему ошибка именно накапливается, а не остаётся постоянной?\n\n'
      'Ответ: Каждый следующий кадр строится по контексту, которого модель не видела на обучении; её ошибка добавляется к ошибке контекста, и контекст уходит от данных всё дальше.',
      'Как сделать так, чтобы на обучении контекст был таким же, как на генерации?',
      text='Video prediction far beyond the training length; rows: Diffusion Forcing, full-sequence diffusion, teacher forcing.',
      figure='videos/df_minecraft_drift.mp4', caption='Video: Chen et al. 2024, Diffusion Forcing project page (played at 0.5×)', layout='focus',
      takeaway='Training on clean context and sampling on own context causes drift.', refs=['df'])

slide('self_forcing', 'Self Forcing: train on your own rollouts', 3,
      'Сказать: Три способа обучать каузальную видео-модель. (a) Teacher forcing: следующий кадр учится по настоящим чистым прошлым кадрам. (b) Diffusion forcing: прошлые кадры — настоящие, но зашумлённые независимо. В обоих случаях на генерации контекст — собственные кадры модели, с ошибками; это exposure bias, и видео «плывёт». (c) Self Forcing делает на обучении ровно то же, что на генерации: авторегрессионный прогон с KV-кэшем на собственных выходах, а потом оценивает весь клип распределительной потерей (DMD, SiD или GAN). Чтобы это помещалось в память, градиент идёт только через последний шаг денойзинга каждого кадра, а сам этот шаг выбирается случайно; прошлые кадры отсоединены от графа. Формулы сверху: только в (c) произведение условных равно совместному распределению сгенерированных кадров. Основа — Wan 2.1 T2V 1.3B; результат — 17 кадров в секунду и задержка меньше секунды на одной H100.\n\n'
      'Вопрос: Почему здесь нельзя просто взять MSE к настоящему видео?\n\n'
      'Ответ: Сгенерированный ролик не обязан совпадать с конкретным настоящим — правдоподобных продолжений много. Нужна потеря на уровне распределения, а не на уровне пары.',
      'Сравним результат на одном промпте.',
      figure='papers/selfforcing_overview.png', caption='Original figure: Huang et al. 2025, Fig. 1', layout='wide',
      steps=[['Teacher forcing', 'Context = clean real frames.'],
             ['Diffusion forcing', 'Context = noisy real frames.'],
             ['Self Forcing', 'Context = own generated frames, as at test time.'],
             ['Affordable', 'Gradient through one random final step per frame.']],
      takeaway='Train under the conditions you sample in.', refs=['selfforcing', 'df'])

slide('sf_compare', 'One prompt, three models', 1,
      'Сказать: Один и тот же промпт про женщину на улице Токио, все ролики 832 × 480, 5 секунд, со страницы проекта Self Forcing. Слева — исходная двунаправленная Wan 2.1 1.3B: 50 шагов с CFG, весь клип сразу. В центре — CausVid: каузальный студент за 4 шага; авторы Self Forcing отмечают, что у него из-за накопления ошибок насыщенность растёт со временем. Справа — Self Forcing: та же каузальная схема, но обучена на собственных прогонах. Итог семинара одной фразой: потоковое видео — это каузальное внимание плюс студент на 4 шага, обученный на собственных прогонах; число шагов здесь задаёт дистилляция, а не решатель.\n\n'
      'Показать: Насыщенность цветов у CausVid к концу ролика и стабильность лица и фона справа.\n\n'
      'Если спросят: Это отобранные авторами примеры; количественное сравнение — в таблицах статьи Self Forcing (VBench и пользовательские предпочтения). У автоматических метрик видео (VBench, FVD) свои ограничения: они плохо ловят физику и долгую согласованность.',
      '',
      text='Prompt: a stylish woman walks down a Tokyo street. Samples selected by the Self Forcing authors.',
      figures=['videos/sf_wan.mp4', 'videos/sf_causvid.mp4', 'videos/sf_selfforcing.mp4'],
      figure_labels=['Wan 2.1 1.3B (teacher, bidirectional)', 'CausVid (causal, few steps)', 'Self Forcing (causal, few steps)'],
      layout='gallery',
      takeaway='Streaming video = causal attention + a 4-step student trained on its own rollouts.', refs=['selfforcing', 'causvid', 'wan'])

main_minutes = sum(s['minutes'] for s in SLIDES if not s.get('appendix'))
assert main_minutes <= 90, main_minutes
assert len({s['key'] for s in SLIDES}) == len(SLIDES)
for s in SLIDES:
    for k in s['refs']:
        assert k in REFS, k
