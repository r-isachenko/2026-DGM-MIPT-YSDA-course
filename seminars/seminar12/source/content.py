"""Seminar 12 slide content: ODE view of sampling, samplers as solvers, video diffusion.

Same slide schema as Seminar 11 (consumed by build.py, render.cjs and script.py).
English slide text, Russian speaker notes. Toy numbers come from plots.py / numbers.json.
"""

REFS = {
    'sde': ['Song et al. · Score-Based Generative Modeling through SDEs · 2021', 'https://arxiv.org/abs/2011.13456'],
    'ddim': ['Song, Meng, Ermon · DDIM · 2021', 'https://arxiv.org/abs/2010.02502'],
    'edm': ['Karras et al. · Elucidating the Design Space (EDM) · 2022', 'https://arxiv.org/abs/2206.00364'],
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
    'wan21': ['Wan 2.1 · official repository (README, model code)', 'https://github.com/Wan-Video/Wan2.1'],
    'wan22': ['Wan 2.2 · official repository', 'https://github.com/Wan-Video/Wan2.2'],
    'wandiff': ['Diffusers · Wan pipelines', 'https://huggingface.co/docs/diffusers/api/pipelines/wan'],
    'rope': ['Su et al. · RoFormer (RoPE) · 2021', 'https://arxiv.org/abs/2104.09864'],
    'teacache': ['Liu et al. · TeaCache · 2024', 'https://arxiv.org/abs/2411.19108'],
    'df': ['Chen et al. · Diffusion Forcing · 2024', 'https://arxiv.org/abs/2407.01392'],
    'dmd': ['Yin et al. · Distribution Matching Distillation · 2023', 'https://arxiv.org/abs/2311.18828'],
    'causvid': ['Yin et al. · CausVid · 2024', 'https://arxiv.org/abs/2412.07772'],
    'selfforcing': ['Huang et al. · Self Forcing · 2025', 'https://arxiv.org/abs/2506.08009'],
    'schedulers': ['Diffusers · schedulers overview', 'https://huggingface.co/docs/diffusers/api/schedulers/overview'],
}

TOY = 'Toy measurement: exact denoiser of a 6-component 2D Gaussian mixture, so every error is a solver error.'

SLIDES = []


def slide(key, title, minutes, notes, transition='', **kw):
    s = dict(key=key, title=title, text=kw.pop('text', ''), eq=kw.pop('eq', []), diagram=None,
             figure=kw.pop('figure', None), takeaway=kw.pop('takeaway', ''), notes=notes,
             refs=kw.pop('refs', []), table=kw.pop('table', None), minutes=minutes, transition=transition)
    s.update(kw)
    SLIDES.append(s)


# =============================================================================== cover
slide('cover', 'ODE samplers and\nvideo diffusion', 1,
      'Сказать: Сегодня одна сквозная мысль. Обученная диффузионная модель или flow-модель задаёт векторное поле, а генерация — это численное решение ODE. Сначала разберём, что именно решает сэмплер, затем сравним решатели на игрушке, где ответ известен точно, и в конце перейдём к видео: там тот же ODE, но каждый вызов сети стоит секунды, поэтому все решения про шаги и сетки становятся решениями про деньги.\n\n'
      'Показать: Три части на титульном слайде: ODE view, samplers, video.',
      'Начнём с эксперимента: одна и та же модель, пять разных сэмплеров.',
      text='Sampling as solving an ODE · DDIM, Heun, DPM-Solver++, UniPC<br>Video latents, 3D attention, Wan · autoregressive video',
      takeaway='Seminar 12 · MIPT / YSDA<br>10 December 2026')

# =============================================================================== part A
slide('one_model', 'One denoiser, five samplers', 3,
      'Сказать: Здесь нет обученной сети. Данные — смесь шести гауссиан, и оптимальный денойзер E[x₀ | x] выписывается в закрытом виде. Значит модель идеальна, и всё, чем отличаются панели, — это сэмплер и число вызовов. Ancestral на 1000 шагов воспроизводит разброс компонент. Euler (на той же сетке он совпадает с DDIM) на 10 вызовах размазывает моды, Heun на 11 вызовах даёт странные кресты, DPM-Solver++ 2M почти попадает.\n\n'
      'Показать: Подписи под панелями: within-mode std 0.119 у данных и ancestral, 0.169 у Euler, 0.320 у Heun, 0.123 у DPM-Solver++.\n\n'
      'Вопрос: Модель одна и та же. Откуда разница?\n\n'
      'Ответ: Только из численного интегрирования. Сэмплер — это решатель уравнения, и при 10 шагах решатели ошибаются по-разному.\n\n'
      'Если спросят: Heun второго порядка, но при 5–6 огромных шагах его коррекция вычисляется в точке, куда Эйлер «перелетел», и это хуже, чем вообще без коррекции. Ниже мы это измерим.',
      'Чтобы говорить о решателях, сначала уточним, какое уравнение они решают.',
      text='The denoiser is exact. Only the sampler and the number of denoiser calls (NFE) change.',
      figure='samplers_grid.png', layout='focus',
      question='The model is identical in all panels. Where does the difference come from?',
      observation='Only from numerical integration: at 10 calls each solver makes a different discretisation error. Heun even loses to Euler here.',
      takeaway='A sampler is a numerical method; NFE is its budget.', refs=['edm', 'kdiff'], details=TOY)

slide('sde_ode', 'Reverse SDE and probability-flow ODE', 4,
      'Сказать: Напомню результат из темы про SDE. У прямого процесса есть обратная SDE и детерминированная probability-flow ODE. У них одинаковые маргиналы p_t при любом t, но траектории разные. Слева траектории SDE дрожат, потому что на каждом шаге добавляется свежий шум. Справа траектории ODE гладкие, и каждая точка шума однозначно переходит в точку данных. Фон — точная маргинальная плотность первой координаты. Оба набора траекторий заканчиваются в тех же трёх полосах.\n\n'
      'Показать: Ось σ идёт слева направо от 20 к 0.01, то есть в направлении генерации.\n\n'
      'Если спросят: В VE-параметризации x = x₀ + σε, g² dt = d(σ²), и ODE становится dx/dσ = −σ∇log p_σ(x).',
      'Обоим уравнениям нужна одна и та же величина — score. Выразим её через денойзер.',
      text='Same marginals p_t for every t; different paths. The ODE maps each noise sample to one data sample.',
      figure='sde_vs_ode.png', layout='focus_formula',
      eq=[r'd\mathbf x=-g(t)^2\,\nabla_{\mathbf x}\log p_t(\mathbf x)\,dt+g(t)\,d\bar{\mathbf w}\qquad\text{(reverse SDE)}',
          r'd\mathbf x=-\tfrac12\,g(t)^2\,\nabla_{\mathbf x}\log p_t(\mathbf x)\,dt\qquad\text{(probability-flow ODE)}'],
      details='Here x = x₀ + σ(t)ε (variance exploding), so g(t)² = dσ²/dt. Both equations need only the score of the noisy marginal.',
      takeaway='Deterministic sampling = integrating the probability-flow ODE.', refs=['sde', 'edm'])

slide('denoiser', 'The denoiser is all a sampler needs', 3,
      'Сказать: Все параметризации, которые мы видели — ε, x₀, score, velocity — это одна и та же информация. По формуле Твиди score выражается через оптимальный денойзер D(x, σ) = E[x₀ | x]. Подставив его в ODE, получаем очень простую форму: производная по σ равна (x − D)/σ. Геометрически поле всегда указывает от текущей точки к денойзированной оценке. На картинке стрелки D(x, σ) − x при σ = 0.8: они тянут к модам, но ещё не различают близкие точки.\n\n'
      'Показать: Стрелки сходятся к шести модам; в центре стрелки короткие — там D близок к среднему.\n\n'
      'Если спросят: ε̂ = (x − D)/σ; это ровно то, что выдаёт ε-предсказывающая сеть. Поэтому любой сэмплер можно писать «через D», не зная, как обучали сеть.',
      'Посмотрим, что делает один шаг Эйлера в этой форме.',
      figure='denoiser_field.png', layout='visual',
      steps=[['Tweedie', 'Score = (D − x) / σ²: the denoiser carries all the information.'],
             ['ε and v', 'ε̂ = (x − D)/σ; for rectified flow v = (x_t − D)/t.'],
             ['ODE in σ', 'Move away from D as σ grows, toward D as σ shrinks.']],
      eq=[r'\nabla_{\mathbf x}\log p_\sigma(\mathbf x)=\frac{D(\mathbf x,\sigma)-\mathbf x}{\sigma^2},\qquad D(\mathbf x,\sigma)=\mathbb E[\mathbf x_0\mid\mathbf x]',
          r'\frac{d\mathbf x}{d\sigma}=\frac{\mathbf x-D(\mathbf x,\sigma)}{\sigma}'],
      display_eq=[r'\frac{d\mathbf x}{d\sigma}=\frac{\mathbf x-D(\mathbf x,\sigma)}{\sigma}'],
      details='EDM form of the probability-flow ODE for x = x₀ + σε. A VP model is handled by rescaling x by its signal coefficient, which does not change the trajectories in these coordinates.',
      takeaway='Every parameterisation is a way to output D(x, σ).', refs=['edm', 'sde'])

slide('ddim_euler', 'DDIM is Euler in the right coordinates', 4,
      'Сказать: Сделаем один шаг Эйлера из σ в σ′. Подставляем производную (x − D)/σ и после одной строки алгебры получаем x′ = D + (σ′/σ)(x − D). Это в точности формула DDIM: оценили x₀, оценили шум, собрали точку на новом уровне шума. Геометрически шаг сохраняет долю σ′/σ остатка x − D и двигается по прямой к D. Поэтому DDIM — не отдельный метод, а метод Эйлера в координатах σ. В исходном DDPM-времени t та же модель даёт гораздо более изогнутые траектории, и Эйлер там хуже.\n\n'
      'Показать: Точка, оценка D и новая точка на одном отрезке.\n\n'
      'Вопрос: Почему на семинаре про DDPM детерминированный DDIM работал хорошо на 50 шагах?\n\n'
      'Ответ: Потому что это Эйлер в координатах, где траектории почти прямые: D меняется медленно на большей части пути.',
      'Ту же самую формулу даёт flow matching.',
      figure='ddim_step.png', layout='visual',
      steps=[['Euler step', 'x′ = x + (σ′ − σ)(x − D)/σ.'],
             ['Same as DDIM', 'Collect terms: x′ = D + (σ′/σ)(x − D).'],
             ['Geometry', 'Keep the fraction σ′/σ of the residual, move toward D.']],
      eq=[r'\mathbf x_{\sigma^{\prime}}=\mathbf x_\sigma+(\sigma^{\prime}-\sigma)\frac{\mathbf x_\sigma-D}{\sigma}=D+\frac{\sigma^{\prime}}{\sigma}\,(\mathbf x_\sigma-D)',
          r'\text{DDIM: }\ \hat{\mathbf x}_0=D,\quad \hat{\boldsymbol\epsilon}=\frac{\mathbf x_\sigma-D}{\sigma},\quad \mathbf x_{\sigma^{\prime}}=\hat{\mathbf x}_0+\sigma^{\prime}\hat{\boldsymbol\epsilon}'],
      display_eq=[r'\mathbf x_{\sigma^{\prime}}=D+\frac{\sigma^{\prime}}{\sigma}\,(\mathbf x_\sigma-D)'],
      details='Karras et al. (EDM, App. C.3.1) note that deterministic DDIM is Euler’s method for the ODE in σ, applied to x/√ᾱ with σ = √((1 − ᾱ)/ᾱ); this σ is not DDPM’s β. In DDPM time t with a linear β schedule the same ODE is much more curved.',
      takeaway='DDIM = first-order Euler on dx/dσ = (x − D)/σ.', refs=['ddim', 'edm'])

slide('fm_same', 'Flow matching integrates the same ODE', 3,
      'Сказать: Для rectified flow x_t = (1 − t)x₀ + tε. Разделим на 1 − t: получится x₀ плюс шум с σ = t/(1 − t). Значит это та же VE-задача в другой шкале, и оптимальный velocity выражается через тот же денойзер: v = (x_t − D)/t. Шаг Эйлера по t снова даёт x′ = D + (t′/t)(x − D), то есть DDIM. Поэтому FlowMatchEulerDiscreteScheduler в SD3 и FLUX — это тот же первый порядок (у Wan в diffusers по умолчанию UniPC). Траектории на картинке посчитаны точно: прямые в начале, изгиб там, где точка «выбирает» моду.\n\n'
      'Показать: Изгибы ближе к концу пути.\n\n'
      'Если спросят: «Прямые» в rectified flow — это условные пути при фиксированной паре (x₀, ε). Маргинальные траектории ODE изогнуты, если не делать reflow.',
      'Теперь можно сравнивать решатели. Начнём с измерения порядка.',
      figure='fm_paths.png', layout='visual',
      steps=[['Change of scale', 'x_t/(1 − t) = x₀ + σε with σ = t/(1 − t).'],
             ['Same denoiser', 'v(x_t, t) = (x_t − D)/t.'],
             ['Euler in t', 'Gives D + (t′/t)(x − D): again DDIM.']],
      eq=[r'\mathbf x_t=(1-t)\mathbf x_0+t\boldsymbol\epsilon\ \Longrightarrow\ \frac{\mathbf x_t}{1-t}=\mathbf x_0+\frac{t}{1-t}\,\boldsymbol\epsilon',
          r'v(\mathbf x_t,t)=\mathbb E[\boldsymbol\epsilon-\mathbf x_0\mid\mathbf x_t]=\frac{\mathbf x_t-D}{t},\qquad \mathbf x_{t^{\prime}}=D+\frac{t^{\prime}}{t}(\mathbf x_t-D)'],
      display_eq=[r'v=\frac{\mathbf x_t-D}{t},\qquad \sigma=\frac{t}{1-t}'],
      details='Convention as in the FLUX discussion: t = 1 is noise, t = 0 is data. Conditional paths are straight; the marginal ODE paths bend where modes separate.',
      takeaway='DDIM, rectified-flow Euler and EDM Euler are one method.', refs=['rf', 'fm', 'sd3'])

# =============================================================================== part B
slide('order', 'Measured order: error versus NFE', 4,
      'Сказать: Возьмём одинаковый начальный шум, посчитаем почти точное решение ODE (Heun на 1500 шагах) и будем мерить расстояние до него. На log-log графике наклон — это порядок метода. У Эйлера наклон −1: удвоили вызовы — ошибка упала вдвое. У Heun и DPM-Solver++ 2M наклон около −2. На 32 вызовах: Эйлер 0.027, Heun 0.013, DPM-Solver++ 0.005. Но слева видно важное: на 6–9 вызовах Heun хуже Эйлера в 5–13 раз (2.835 против 0.214, 0.665 против 0.138). Порядок — это асимптотика маленького шага; на гигантских шагах она ничего не гарантирует.\n\n'
      'Показать: Пунктиры с наклонами −1 и −2; левая часть, где оранжевая кривая выше синей.\n\n'
      'Вопрос: Почему у Heun NFE = 2N − 1, а не 2N?\n\n'
      'Ответ: На последнем шаге в σ = 0 коррекцию не делают: делить на σ = 0 нельзя, и EDM делает там обычный шаг Эйлера.',
      'Порядок метода — не единственный рычаг. Не менее важно, где поставить шаги.',
      figure='order.png', layout='focus', text='Distance to the converged ODE solution from the same initial noise, Karras grid.',
      question='Why does Heun cost 2N − 1 calls for N steps?',
      observation='The last step lands on σ = 0, where the correction would divide by zero; EDM uses a plain Euler step there.',
      eq=[r'\text{local error}=O(h^{p+1})\ \Rightarrow\ \text{global error}=O(h^{p})=O(\mathrm{NFE}^{-p})',
          r'\text{Heun: }\ \mathbf x^{\prime}=\mathbf x+\tfrac{h}{2}\big(f(\mathbf x,\sigma)+f(\tilde{\mathbf x},\sigma^{\prime})\big),\quad \tilde{\mathbf x}=\mathbf x+h f(\mathbf x,\sigma)'],
      display_eq=[], details=TOY + ' Reference: Heun with 1500 Karras steps.',
      takeaway='Higher order wins only once the steps are small enough.', refs=['edm'])

slide('schedules', 'Where to put the steps matters as much', 4,
      'Сказать: Слева — куда попадают 12 вызовов при трёх сетках. Равномерная по σ сетка тратит почти все шаги на σ > 5, где поле почти линейно, и почти ничего не оставляет на малых σ. Справа — Эйлер с этими сетками. На 12 вызовах равномерная сетка даёт ошибку 0.92, логарифмическая 0.094, Karras 0.081: в десять раз лучше при той же цене. Karras с ρ = 7 — это логарифмическая сетка, ещё немного сдвинутая к малым σ.\n\n'
      'Показать: Серая линия слева — почти горизонтальна до последнего шага.\n\n'
      'Если спросят: Формула Karras: σᵢ = (σ_max^{1/ρ} + i/(N−1)(σ_min^{1/ρ} − σ_max^{1/ρ}))^ρ. При ρ → ∞ это log-uniform.',
      'Почему именно туда? Посмотрим, где траектория поворачивает.',
      figure='schedules.png', layout='focus', text='Same Euler solver, same 12 calls; only the grid changes.',
      eq=[r'\sigma_i=\Big(\sigma_{\max}^{1/\rho}+\tfrac{i}{N-1}\big(\sigma_{\min}^{1/\rho}-\sigma_{\max}^{1/\rho}\big)\Big)^{\rho},\qquad \rho=7'],
      display_eq=[], details=TOY + ' σ_max = 20, σ_min = 0.004.',
      takeaway='A good grid can buy more than a better solver.', refs=['edm'])

slide('curvature', 'Steps belong where the path turns', 2,
      'Сказать: Измерим, насколько поворачивает направление dx/dσ на единицу log σ вдоль точных траекторий. Пока шум огромный, поле почти радиальное и прямое. Около σ ≈ 1 точки выбирают моду, и направление резко меняется. При малых σ траектория снова прямая — она просто сжимается к центру моды. Хорошая сетка ставит шаги плотнее там, где поворот, то есть в середине и в конце.\n\n'
      'Показать: Острый пик около σ ≈ 1.\n\n'
      'Если спросят: Для изображений пик шире: разные масштабы деталей «решаются» на разных σ, поэтому и нужен гладкий сдвиг к малым σ, а не одна точка.',
      'Эйлер считает D постоянным на шаге. Можно ли решить ту часть, которая известна точно?',
      figure='curvature.png', layout='visual',
      steps=[['Large σ', 'Field is almost radial: few steps are enough.'],
             ['σ ≈ 1 here', 'Samples choose a mode: the direction turns sharply.'],
             ['Small σ', 'Contraction to the mode: straight again.']],
      takeaway='Karras-type grids are dense where the direction changes.', refs=['edm'], details=TOY)

slide('exp_int', 'Exponential integrators: solve the linear part exactly', 4,
      'Сказать: В уравнении dx/dσ = x/σ − D/σ есть линейная часть x/σ, которую можно проинтегрировать точно, и нелинейная часть D. Метод вариации постоянных даёт точную формулу: x′ равно (σ′/σ)x плюс интеграл от D по λ = −log σ с экспоненциальным весом. Вся ошибка теперь только в том, как мы приближаем D внутри шага. Если считать D константой — получаем DDIM. Если линейной по λ функцией — DPM-Solver++ второго порядка.\n\n'
      'Показать: Четыре строки сверху вниз; третья строка совпадает с формулой DDIM.\n\n'
      'Если спросят: DPM-Solver исходно писали для ε-предсказания; DPM-Solver++ переписан для x₀ (D), и именно эта версия стабильнее с guidance.',
      'Посмотрим, что значит «D линейна по λ» на картинке.',
      layout='derivation', text='Write the ODE as linear part + denoiser term; only D needs approximating. λ = −log σ.',
      derivation=[['ODE', 'Linear term x/σ is known exactly.', r'\frac{d\mathbf x}{d\sigma}=\frac{\mathbf x}{\sigma}-\frac{D(\mathbf x,\sigma)}{\sigma}'],
                  ['Exact solution', 'Variation of constants in λ = −log σ.', r'\mathbf x_{\sigma^{\prime}}=\frac{\sigma^{\prime}}{\sigma}\mathbf x_\sigma+\sigma^{\prime}\!\int_{\lambda}^{\lambda^{\prime}}\! e^{\ell}\,D_{\ell}\,d\ell'],
                  ['D constant', 'First order: DDIM.', r'\mathbf x_{\sigma^{\prime}}=\frac{\sigma^{\prime}}{\sigma}\mathbf x_\sigma+\Big(1-\frac{\sigma^{\prime}}{\sigma}\Big)D_i'],
                  ['D linear in λ', 'Second order from the previous call: 2M.', r'\tilde D=\Big(1+\frac{1}{2r}\Big)D_i-\frac{1}{2r}D_{i-1},\quad r=\frac{h_{i-1}}{h_i}']],
      eq=[r'\mathbf x_{\sigma^{\prime}}=\frac{\sigma^{\prime}}{\sigma}\mathbf x_\sigma+\sigma^{\prime}\int_{\lambda}^{\lambda^{\prime}}e^{\ell}D_\ell\,d\ell,\qquad \lambda=-\log\sigma',
          r'\text{DPM-Solver++ 2M: }\ \mathbf x_{i+1}=\frac{\sigma_{i+1}}{\sigma_i}\mathbf x_i-\big(e^{-h_i}-1\big)\tilde D,\quad h_i=\lambda_{i+1}-\lambda_i'],
      display_eq=[], details='Multistep (2M) reuses D from the previous step, so it costs one call per step, unlike Heun. For VP models the same formula holds with α-scaling.',
      takeaway='Exponential integrators approximate only D, not the whole vector field.', refs=['dpm', 'dpmpp'])

slide('multistep', 'What the solver assumes inside a step', 3,
      'Сказать: Чёрная кривая — первая координата D вдоль точной траектории, по оси λ. Точки — где сэмплер на 10 шагах вызывает сеть. Синие горизонтальные отрезки — DDIM: на всём шаге D считается равной значению в начале. Оранжевые пунктиры — 2M: продолжает прямую через две последние точки. Там, где D меняется плавно, прямая гораздо точнее константы. Но смотрите на излом около λ ≈ 0.5: там 2M проскакивает дальше, чем нужно. Это та же причина, по которой высокий порядок плохо ведёт себя на больших шагах и при сильном guidance.\n\n'
      'Показать: Оранжевый отрезок после излома уходит ниже кривой.',
      'Сведём решатели в одну таблицу.',
      figure='multistep.png', layout='visual',
      steps=[['DDIM', 'Hold D fixed over the step.'],
             ['2M', 'Extrapolate D linearly in λ from two calls.'],
             ['Failure mode', 'At a sharp bend the extrapolation overshoots.']],
      takeaway='Multistep methods buy order with memory, not extra calls.', refs=['dpmpp'], details=TOY)

slide('solvers', 'Solver families at a glance', 2,
      'Сказать: Сводка. Эйлер/DDIM — один вызов на шаг, первый порядок, очень устойчив. Heun — второй порядок, но два вызова на шаг. DPM-Solver++ 2M — второй порядок за один вызов благодаря памяти. UniPC добавляет корректор, который использует вызов сети в предсказанной (ещё не скорректированной) точке — этот же вызов всё равно нужен следующему шагу, поэтому порядок повышается без лишних вызовов. Ancestral и SDE-варианты добавляют шум. Имена в diffusers — в приложении.\n\n'
      'Если спросят: «Karras» в названии сэмплера — это сетка, а не решатель.',
      'Стоит ли добавлять шум? Сравним ODE и SDE на той же игрушке.',
      layout='standard', text='Calls per step and memory decide the real cost, not the order alone.',
      table=[['Sampler', 'Order', 'Calls / step', 'Memory', 'Typical use'],
             ['Euler · DDIM · FM Euler', '1', '1', '—', 'robust, many steps'],
             ['Heun (EDM)', '2', '2', '—', '≥ 30 calls'],
             ['DPM-Solver++ 2M', '2', '1', 'previous D', '10–30 calls, guidance'],
             ['UniPC', '2–3', '1', 'previous outputs', '5–20 calls, video default'],
             ['Euler ancestral · SDE', '1', '1', 'fresh noise', 'variety, error forgetting']],
      takeaway='Name = solver + grid; the grid is a separate choice.', refs=['edm', 'dpmpp', 'unipc'])

slide('stochastic', 'Adding noise: what changes and what does not', 4,
      'Сказать: Слева — распределение: внутримодовый разброс образцов. Оба семейства сходятся к правильному 0.12. На малом числе шагов ODE оставляет лишний разброс (0.17 у Эйлера на 10 шагах), а ancestral, наоборот, слишком сжимает (0.103 на 16 шагах). Справа — индивидуальные образцы от одного и того же начального шума. ODE сходится к одной точке, ошибка падает как 1/N. Ancestral не сходится вообще: финальная точка не определяется начальным шумом — на одну и ту же моду он попадает примерно в 20 % случаев, как случайный выбор.\n\n'
      'Показать: Правая оранжевая линия горизонтальна.\n\n'
      'Вопрос: Что это значит для seed в интерфейсе генерации картинок?\n\n'
      'Ответ: С ODE-сэмплером seed фиксирует картинку, а увеличение шагов её уточняет. С ancestral seed фиксирует только последовательность шумов, и при смене числа шагов картинка меняется целиком.\n\n'
      'Если спросят: EDM показывает, что шум может исправлять накопленную ошибку несовершенной модели. В их экспериментах лучший результат на ImageNet-64 получен со стохастическим сэмплером, а на CIFAR-10 — с детерминированным; количество шума подбирают для модели.',
      'Ещё один фактор, который меняет поле, — guidance.',
      figure='stochastic.png', layout='focus',
      question='What does this mean for a fixed seed in an image generator?',
      observation='With an ODE sampler, the seed fixes the image and more steps refine it. With an ancestral sampler, changing the step count changes the image.',
      eq=[r'\sigma_{\uparrow}=\sqrt{\frac{\sigma^{\prime 2}(\sigma^2-\sigma^{\prime 2})}{\sigma^2}},\qquad \sigma_{\downarrow}=\sqrt{\sigma^{\prime 2}-\sigma_{\uparrow}^2}',
          r'\mathbf x^{\prime}=\mathbf x+(\sigma_{\downarrow}-\sigma)\frac{\mathbf x-D}{\sigma}+\sigma_{\uparrow}\,\mathbf z,\qquad \mathbf z\sim\mathcal N(0,I)'],
      display_eq=[], details=TOY + ' Ancestral step: deterministic move to σ↓, then fresh noise of size σ↑.',
      takeaway='Noise keeps the distribution, not the individual sample.', refs=['edm', 'kdiff'])

slide('cfg', 'Guidance makes the vector field stiffer', 4,
      'Сказать: Слева — образцы класса при w = 1 и w = 7 (два класса по три моды; CFG с точными условным и безусловным денойзерами). При w = 1 это просто условное распределение — круглые компоненты. При w = 7 образцы вытягиваются в отрезки: guidance экстраполирует от безусловной оценки к условной и выталкивает точки за пределы настоящих компонент. Это двумерный аналог пересвеченных картинок при большом CFG. Справа — ошибка решателей при w = 7. Поле D_u + w(D_c − D_u) резко меняется, и решатели высокого порядка страдают сильнее: на 16 вызовах Эйлер даёт 0.059, DPM-Solver++ 2M — 0.10, Heun — 0.40. Только к 24–32 вызовам порядок снова выигрывает. Именно поэтому авторы DPM-Solver++ рекомендуют для сильного guidance второй порядок, а не третий, и многошаговую, а не одношаговую схему.\n\n'
      'Показать: На правом графике оранжевая линия Heun на 9 вызовах — 9.6.\n\n'
      'Вопрос: Сколько вызовов сети на самом деле стоит один шаг с CFG?\n\n'
      'Ответ: Два: условный и безусловный (или один батч двойного размера). Поэтому дистилляция guidance — как во FLUX dev — сразу вдвое удешевляет сэмплирование.',
      'Соберём из этого практический рецепт.',
      figure='cfg.png', layout='focus',
      question='How many network evaluations does one CFG step really cost?',
      observation='Two (conditional and unconditional), or one double-size batch. Guidance distillation halves the cost.',
      eq=[r'D_w(\mathbf x,\sigma)=D_u(\mathbf x,\sigma)+w\,\big(D_c(\mathbf x,\sigma)-D_u(\mathbf x,\sigma)\big)'],
      display_eq=[], details=TOY + ' Class 1 = three alternate modes; reference: Heun with 3000 steps at w = 7.',
      takeaway='Strong guidance: prefer low-order multistep, or more steps.', refs=['cfg', 'dpmpp'])

slide('recipe', 'Choosing a sampler by budget', 2,
      'Сказать: Практический рецепт. Если вызовов много (30 и больше), почти всё сходится: Эйлер или DDIM — простой и устойчивый выбор. В диапазоне 10–25 вызовов выигрывают многошаговые решатели: DPM-Solver++ 2M с Karras-сеткой или UniPC; для flow-моделей — их flow-варианты со сдвигом сетки. Если нужно 1–8 вызовов, никакой решатель не спасёт: нужна дистиллированная модель, как Turbo, Lightning и LCM на прошлом семинаре, или consistency / DMD, о которых будет лекция.\n\n'
      'Если спросят: Ancestral удобен, когда нужна вариативность при перегенерации, но с ним нельзя «добавить шагов к понравившейся картинке».',
      'Теперь перенесём всё это в видео, где один вызов сети стоит в десятки раз дороже.',
      layout='method_comparison', text='',
      columns=[['≥ 30 calls', [['Solver', 'Euler / DDIM or Heun'], ['Grid', 'Karras or shifted'], ['Why', 'All methods converge; keep it simple']]],
               ['10–25 calls', [['Solver', 'DPM-Solver++ 2M, UniPC'], ['Grid', 'Karras; shift for flow models'], ['Watch', 'High CFG: 2M, not 3M']]],
               ['1–8 calls', [['Solver', 'Distilled student'], ['Examples', 'Turbo, Lightning, LCM, DMD'], ['Why', 'Solvers stop helping at this budget']]]],
      takeaway='Budget first, then solver, grid and guidance together.', refs=['dpmpp', 'unipc', 'edm'])

# =============================================================================== part C
slide('tokens', 'Why video changes the budget', 3,
      'Сказать: Посчитаем токены на один вызов денойзера. FLUX на 1024² — 4 096 токенов. Wan 2.1 на 480p и 81 кадр — 32 760 токенов: в 8 раз больше токенов и в 64 раза больше пар для внимания. 720p — 75 600 токенов, HunyuanVideo на 129 кадрах — почти 119 тысяч, это уже в 841 раз дороже по вниманию, чем FLUX. LTX-Video выделяется: за счёт агрессивного VAE у него всего 6 144 токена. Все эти числа — просто арифметика по размеру латента.\n\n'
      'Показать: Логарифмическая шкала; подписи справа — во сколько раз больше пар внимания, чем у FLUX.\n\n'
      'Если спросят: У SD 1.5 нет патчей; 64 × 64 — это самый детальный уровень U-Net, где стоит self-attention.',
      'Первый рычаг — сжать видео по времени ещё до диффузии.',
      figure='tokens.png', layout='focus', text='Tokens per denoiser call = latent frames × latent height × width ÷ patch size.',
      eq=[r'N=\Big(1+\frac{F-1}{4}\Big)\cdot\frac{H}{16}\cdot\frac{W}{16}\quad(\text{VAE }4\times8\times8,\ \text{patch }1\times2\times2)',
          r'\text{Wan 2.1, }832\times480,\ F=81:\quad N=21\cdot30\cdot52=32\,760'],
      display_eq=[], details='Attention cost per layer grows as N². Counts are arithmetic from the published VAE and patch sizes.',
      takeaway='One video call ≈ tens of image calls; every saved step matters.', refs=['wan', 'hunyuan', 'cogvideox', 'ltx'])

slide('vae3d', 'Causal 3D VAE: compress time as well', 4,
      'Сказать: Видео-VAE сжимает не только пространство (8 × 8), но и время (в 4 раза). Важная деталь — каузальность: свёртки по времени смотрят только на текущий и прошлые кадры. Поэтому первый кадр кодируется отдельно, а дальше каждые 4 кадра дают один латентный кадр: 1 + 4k кадров → 1 + k латентов. Отсюда «странные» числа кадров вроде 81 и 129. Бонус каузальности: одиночная картинка — это видео из одного кадра, и одна и та же модель учится на картинках и на видео. LTX-Video идёт дальше: 32 × 32 × 8 и 128 каналов, поэтому токенов мало.\n\n'
      'Показать: Цвета групп кадров совпадают с цветами латентов.\n\n'
      'Если спросят: Ошибки VAE видны как мерцание деталей между кадрами; поэтому качество видео-VAE — отдельная большая часть статей Wan и HunyuanVideo.',
      'Латент нужно превратить в последовательность токенов.',
      figure='vae3d.png', layout='visual',
      steps=[['Causal in time', 'Each latent frame sees only current and past pixels.'],
             ['1 + 4k → 1 + k', 'Frame 0 alone, then groups of four frames.'],
             ['Image = 1 frame', 'Joint image and video training with one model.']],
      takeaway='Frame counts like 81 and 129 come from 1 + 4k.', refs=['wan', 'hunyuan', 'cogvideox', 'ltx'])

slide('spacetime', 'Spacetime patches and 3D RoPE', 2,
      'Сказать: Латент режется на патчи 1 × 2 × 2 и вытягивается в одну последовательность — как в DiT для картинок, только с осью времени. Чтобы внимание знало, где токен, используется 3D RoPE: каналы каждой головы делятся на три группы, которые поворачиваются по индексу кадра, строки и столбца. В статье Wan это не описано — это видно в официальном коде (rope_apply в wan/modules/model.py). Скалярное произведение q·k тогда зависит только от сдвигов Δf, Δh, Δw. Это то же самое, что позиционные ID в FLUX и Kontext, плюс ось времени.\n\n'
      'Если спросят: Относительность позиции позволяет генерировать видео другой длины и разрешения, чем при обучении, хотя качество вне диапазона обучения падает.',
      'Кто с кем должен общаться в этой последовательности?',
      figure='spacetime.png', layout='focus',
      takeaway='A video is one long token sequence with (f, h, w) positions.', refs=['wan', 'wan21', 'rope'])

slide('attention', 'Factorised or full 3D attention?', 3,
      'Сказать: Матрицы показывают, какие пары токенов разрешены. Ранние модели — VDM, AnimateDiff, Stable Video Diffusion — использовали факторизацию: пространственное внимание внутри кадра и отдельное временное внимание по одной позиции через кадры. Это дёшево и позволяет дообучать картиночную модель. Современные модели — CogVideoX, HunyuanVideo, Wan — используют полное 3D-внимание: каждый токен видит все. Последняя матрица — кадрово-каузальная маска, к ней вернёмся в авторегрессионном видео.\n\n'
      'Вопрос: Что не может выразить факторизованное внимание за один слой?\n\n'
      'Ответ: Связь между разными позициями в разных кадрах — например, объект, который сдвинулся. Временное внимание сравнивает только одну и ту же позицию, и движение приходится собирать через несколько слоёв.',
      'Посмотрим, как устроен один блок полной 3D-модели на примере Wan.',
      figure='attention_masks.png', layout='focus',
      question='What can a single factorised layer not express?',
      observation='A link between different positions in different frames, such as an object that moved. Motion must be assembled across several layers.',
      takeaway='Full 3D attention models motion directly, at N² cost.', refs=['vdm', 'animatediff', 'svd', 'cogvideox', 'wan'])

slide('wan_block', 'Inside a Wan block', 2,
      'Сказать: Блок Wan простой. Self-attention по всем видео-токенам с 3D RoPE. Затем cross-attention: запросы из видео, ключи и значения — токены umT5; текст не входит в общую последовательность, в отличие от MMDiT во FLUX и HunyuanVideo. Затем FFN. Время t превращается одной общей MLP в шесть модуляций scale/shift/gate, которые используют все блоки; при этом каждый блок добавляет к ним свой обучаемый набор смещений. Число блоков (30 и 40) — из README Wan 2.1, в статье этой таблицы нет. Выход после unpatchify — velocity для каждого латентного вокселя. Обучение — rectified flow, то есть ровно ODE из первой части.\n\n'
      'Если спросят: HunyuanVideo, наоборот, использует двухпотоковые, а затем однопотоковые блоки, как FLUX, мультимодальную LLM в роли текстового энкодера и дополнительно pooled-признаки CLIP как глобальное условие.',
      'Как такой модели передать картинку для image-to-video?',
      figure='wan_block.png', layout='visual',
      steps=[['Self-attention', 'All video tokens, 3D RoPE.'],
             ['Cross-attention', 'Text from umT5 as keys and values.'],
             ['Time modulation', 'One shared MLP gives scale, shift and gate.']],
      takeaway='Wan: full 3D self-attention + text cross-attention + flow matching.', refs=['wan', 'wan21', 'hunyuan'])

slide('i2v', 'Image-to-video: condition on the first frame', 2,
      'Сказать: Для image-to-video Wan не меняет блоки. Первый кадр плюс нули кодируется тем же VAE в латент, к нему добавляется маска «какие кадры даны», и всё это конкатенируется с шумным латентом по каналам: 16 + 16 + 4 = 36. Дополнительно CLIP-признаки картинки идут через отдельное cross-attention. Первый кадр модель видит как чистое свидетельство, а движение достраивает сама.\n\n'
      'Если спросят: Маска на 4 канала потому, что один латентный кадр соответствует четырём пиксельным; маска 81 кадра укладывается в 4 × 21.',
      'Перейдём к обучению: почему видео требует другой сетки по времени?',
      figure='i2v.png', layout='visual',
      steps=[['Concatenate', 'Noisy latent + first-frame latent + mask.'],
             ['Image tokens', 'CLIP features via extra cross-attention.'],
             ['Same sampler', 'Only the input changes; the ODE does not.']],
      takeaway='Conditioning changes the inputs, not the sampler.', refs=['wan'])

slide('shift', 'Why more tokens need a shifted time grid', 4,
      'Сказать: При одном и том же t большая картинка «менее шумная», чем маленькая. Причина в избыточности: соседние пиксели почти одинаковы, и при усреднении до грубой сетки шум сокращается. Слева SNR после усреднения до 256²: кривые для 512² и 1024² выше. Чтобы на грубом масштабе было то же отношение сигнал/шум, нужно взять большее t. Из условия равенства SNR получается ровно формула сдвига из SD3 с α = √(m/n). Справа после сдвига кривые совпадают. В видео токенов ещё больше, и временная избыточность тоже есть, поэтому сдвиг больше.\n\n'
      'Показать: Справа три кривые лежат друг на друге.\n\n'
      'Если спросят: Мы сравниваем только грубый масштаб; детали высокого разрешения при этом «решаются» позже, что и нужно.',
      'Как сдвиг выглядит в сетке сэмплера?',
      figure='shift_snr.png', layout='focus_formula',
      eq=[r'\mathrm{SNR}_{\text{coarse}}(t)=\frac{(1-t)^2}{t^2}\cdot\frac{m}{n}\ \ \Rightarrow\ \ \frac{t_m}{1-t_m}=\sqrt{\frac{m}{n}}\,\frac{t_n}{1-t_n}',
          r't_m=\frac{\alpha\,t_n}{1+(\alpha-1)\,t_n},\qquad \alpha=\sqrt{m/n}'],
      details='Computed in closed form: average-pooling k × k independent noise divides its variance by k² = m/n while a smooth signal is preserved. SD3 (Section 5.3.2, Eq. 23) reaches the same formula by matching the uncertainty of estimating a constant image, notes that this assumption is crude, and tunes α by hand (α = 3 at 1024²).',
      takeaway='Shift keeps the coarse-scale SNR schedule fixed as N grows.', refs=['sd3', 'wan'])

slide('shift_grid', 'Sampling a video: shift, steps and CFG', 2,
      'Сказать: В сэмплере сдвиг — это преобразование сетки. При α = 1 шаги равномерны по t. При α = 3 и 5 больше шагов приходится на шумную часть, где формируются композиция и движение. Справа — гистограмма 50 шагов: при α = 5 около 18 из 50 приходится на t > 0.9. В diffusers для Wan 2.1 рекомендуют flow_shift около 3 для 480p и 5 для 720p — отношение близко к √(m/n) ≈ 1.5. Сэмплер по умолчанию — UniPC, 50 шагов, CFG около 5. Официальный README Wan для T2V 1.3B советует другое: sample_shift 8–12 и guidance 6. Значения сдвига — эмпирические и зависят от реализации; в практике 5 мы пробуем и 3, и 8.\n\n'
      'Если спросят: Слишком большой сдвиг даёт мало шагов на детали — видео становится мыльным; слишком маленький — ломается композиция и движение.',
      'Новая версия Wan даже разделила эти два режима между двумя сетями.',
      figure='shift_schedule.png', layout='focus',
      text='Diffusers recommends flow_shift ≈ 3 for Wan 2.1 at 480p and ≈ 5 at 720p.',
      takeaway='Shift and step count must be chosen together.', refs=['wandiff', 'wan21', 'sd3'])

slide('wan22', 'Wan 2.2: experts for high and low noise', 2,
      'Сказать: В Wan 2.2 A14B две сети по 14 миллиардов параметров: эксперт для высокого шума отвечает за композицию и движение, эксперт для низкого шума — за детали. Переключение происходит на фиксированном пороге SNR. Всего 27B параметров, но на каждом вызове работает только один эксперт, поэтому стоимость шага как у 14B. Это та же идея, что базовая модель и refiner в SDXL, только внутри одного цикла сэмплирования. Сетка и сдвиг теперь решают ещё и то, сколько вызовов достанется каждому эксперту.\n\n'
      'Если спросят: Подробности обучения экспертов в официальном репозитории; это не одна статья, поэтому цифры берём только оттуда.',
      'Посчитаем, во что обходится одно видео, и какие рычаги остаются.',
      figure='wan22.png', layout='visual',
      steps=[['High-noise expert', 'Layout and motion, t above the switch.'],
             ['Low-noise expert', 'Detail and texture below the switch.'],
             ['Cost per call', 'One 14B expert, though 27B in total.']],
      takeaway='Different noise levels can use different networks.', refs=['wan22'])

slide('video_cost', 'Cost of one video and the levers', 2,
      'Сказать: Одно видео — это примерно 50 шагов, умноженные на 2 из-за CFG, умноженные на проход трансформера по 33 тысячам токенов. Рычаги, которые мы обсудили сегодня: решатель и сетка — меньше шагов; дистилляция guidance — один вызов на шаг; дистилляция шагов — 4 шага вместо 50; кэширование — пропуск части вызовов. Первые два мы разобрали на игрушке, последние два разберём дальше.',
      'Начнём с самого дешёвого рычага — кэширования.',
      figure='video_cost.png', layout='visual',
      steps=[['Steps', 'Solver + grid: 50 → 20–30.'],
             ['CFG', 'Guidance distillation: ×2 → ×1.'],
             ['Distillation', 'Few-step students: → 4 steps.'],
             ['Caching', 'Reuse features between steps.']],
      takeaway='Video speed-ups multiply: steps × CFG × cost per call.', refs=['wan', 'causvid', 'teacache'])

slide('cache', 'Reusing computation between steps', 2,
      'Сказать: Соседние шаги ODE близки, поэтому выход модели часто меняется мало. На игрушечном rectified flow с 50 шагами и сдвигом 3 видно, что в начале velocity почти не меняется, в середине (выбор моды) меняется сильно, в конце снова медленно. В 27 из 49 переходов изменение меньше 10 %. TeaCache использует эту идею на реальных видео-моделях: оценивает изменение выхода по изменению входа, модулированного временем, и при малом изменении переиспользует закэшированный остаток трансформера вместо полного прохода.\n\n'
      'Если спросят: Это компромисс: каждый пропуск — это ошибка, похожая на ошибку грубого шага. Порог подбирают по качеству.',
      'Другой путь к скорости и длине — генерировать видео не целиком, а по кадрам.',
      figure='cache.png', layout='focus', text='Toy rectified flow: relative change of the model output between consecutive steps.',
      takeaway='Where the output barely changes, a cached result is a cheap step.', refs=['teacache'], details=TOY)

slide('forcing', 'From a clip to a stream: noise levels per frame', 4,
      'Сказать: Каждая строка — один вызов денойзера, каждый столбец — кадр, цвет — уровень шума (чёрный — шум, белый — чисто). Обычная видео-диффузия держит все кадры на одном уровне и выдаёт весь клип сразу. Покадровая авторегрессия очищает один кадр за другим, глядя на чистые прошлые. Diffusion Forcing учит модель с независимым уровнем шума у каждого кадра; тогда можно, например, держать будущие кадры шумнее прошлых — в статье это расписание «zig-zag», — и генерировать поток неограниченной длины.\n\n'
      'Вопрос: Что нужно изменить в архитектуре, чтобы прошлые кадры можно было не пересчитывать?\n\n'
      'Ответ: Сделать внимание кадрово-каузальным (последняя матрица на слайде про внимание) — тогда ключи и значения прошлых кадров можно хранить в KV-кэше.',
      'Но хорошие видео-модели двунаправленные и медленные. Как получить каузальную и быструю?',
      figure='forcing.png', layout='focus',
      question='What must change so that past frames need not be recomputed?',
      observation='Attention must be frame-causal; then keys and values of past frames can be stored in a KV cache.',
      takeaway='Per-frame noise levels turn a clip model into a stream model.', refs=['df'])

slide('causvid', 'CausVid: a causal few-step student', 2,
      'Сказать: CausVid берёт медленную двунаправленную модель как учителя и учит каузального студента, который генерирует по кускам за 4 вызова. Сначала студента инициализируют регрессией на пары «шум → результат ODE учителя», затем дистиллируют через DMD — сопоставление распределений, о нём будет лекция. На генерации прошлые куски лежат в KV-кэше, и задержка определяется одним куском, а не всем роликом.\n\n'
      'Если спросят: Учитель двунаправленный, а студент каузальный — это асимметричная дистилляция; учитель видит будущее, студент нет.',
      'Остаётся проблема: на обучении студент видит одно, на генерации — другое.',
      figure='causvid.png', layout='visual',
      steps=[['Teacher', 'Bidirectional, many steps; only for training.'],
             ['Student', 'Frame-causal, 4 steps per chunk.'],
             ['Streaming', 'KV cache over clean past chunks.']],
      takeaway='Distillation removes both the steps and the look-ahead.', refs=['causvid', 'dmd'])

slide('self_forcing', 'Self Forcing: train on your own rollouts', 3,
      'Сказать: При teacher forcing контекст на обучении — настоящие кадры, а на генерации — собственные, с ошибками. Это exposure bias: ошибки накапливаются, видео «плывёт». Self Forcing делает на обучении ровно то же, что на генерации: авторегрессионный прогон с KV-кэшем на собственных выходах, а потом оценивает весь клип распределительной потерей (DMD, SiD или GAN). Чтобы это помещалось в память, градиент идёт только через последний шаг денойзинга каждого кадра.\n\n'
      'Вопрос: Почему здесь нельзя просто взять MSE к настоящему видео?\n\n'
      'Ответ: Сгенерированный ролик не обязан совпадать с конкретным настоящим — правдоподобных продолжений много. Нужна потеря на уровне распределения, а не на уровне пары.',
      'Подведём итоги.',
      figure='self_forcing.png', layout='visual',
      steps=[['Gap', 'Training context ≠ test context.'],
             ['Rollout', 'Generate with the KV cache, as at test time.'],
             ['Loss', 'Distribution-level score on the whole clip.']],
      takeaway='Train under the conditions you sample in.', refs=['selfforcing', 'df'])

slide('takeaways', 'Takeaways', 2,
      'Сказать: Пять мыслей. Сэмплер — численный решатель одной ODE, а модель — это денойзер. DDIM, Эйлер для flow matching и Эйлер в EDM — один метод. Ошибка зависит от порядка, сетки и guidance вместе, и высокий порядок выигрывает только на достаточно малых шагах. Шум сохраняет распределение, но не отдельный образец. В видео всё то же самое, но токенов в десятки раз больше, поэтому сдвиг сетки, кэширование, дистилляция и авторегрессия — не оптимизации, а необходимость.',
      '', layout='recap',
      steps=[['Sampler = ODE solver', 'The model supplies D(x, σ); DDIM is Euler in σ or t.'],
             ['Order, grid, guidance', 'Measure them together; high order needs small steps.'],
             ['Noise', 'Ancestral keeps the distribution, not the sample for a seed.'],
             ['Video = more tokens', '3D VAE, full 3D attention, larger time shift.'],
             ['Stream generation', 'Causal students, KV cache, train on own rollouts.']],
      takeaway='Fewer, better-placed calls matter most where each call is expensive.', refs=['edm', 'wan', 'selfforcing'])

# =============================================================================== appendix
slide('diffusers', 'Appendix · sampler names in diffusers', 0,
      'Сказать: Справочная таблица для практики. Обратите внимание, что Karras и сдвиг — это флаги планировщика, а не отдельные решатели.',
      '', layout='standard', appendix=True,
      text='Same solver families as in the table; the grid is a constructor flag.',
      table=[['Method', 'Diffusers scheduler', 'Key arguments'],
             ['DDIM', 'DDIMScheduler', 'eta = 0 gives the ODE'],
             ['Euler · ancestral', 'EulerDiscrete · EulerAncestralDiscrete', 'use_karras_sigmas'],
             ['Heun', 'HeunDiscreteScheduler', 'use_karras_sigmas'],
             ['DPM-Solver++ 2M', 'DPMSolverMultistepScheduler', 'algorithm_type, solver_order=2'],
             ['UniPC', 'UniPCMultistepScheduler', 'flow_shift for Wan'],
             ['Flow Euler', 'FlowMatchEulerDiscreteScheduler', 'shift, use_dynamic_shifting']],
      takeaway='Swap schedulers with Scheduler.from_config(pipe.scheduler.config, …).', refs=['schedulers', 'wandiff'])

main_minutes = sum(s['minutes'] for s in SLIDES if not s.get('appendix'))
assert main_minutes <= 90, main_minutes
assert len({s['key'] for s in SLIDES}) == len(SLIDES)
for s in SLIDES:
    for k in s['refs']:
        assert k in REFS, k
