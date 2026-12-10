"""Archived ODE part of Seminar 12 (slides one_model ... recipe), removed when the seminar became video-only.

Not read by the build. To restore, paste these slide() calls into content.py after the cover slide
(they use REFS keys sde, ddim, edm, dpm, dpmpp, unipc, rf, fm, cfg, kdiff, songblog, rfblog, schedulers
and the TOY string, all kept in content.py) and re-add the solver cells to practice.py.
Figures: ../assets/ode_*.png from plots_ode.py (numbers in numbers_ode.json); toy model in toy.py.
Last built with the full deck in commit 27457f9.
"""

TOY = 'Toy measurement: exact denoiser of a 6-component 2D Gaussian mixture, so every error is a solver error.'
SLIDES = []


def slide(key, title, minutes, notes, transition='', **kw):
    SLIDES.append(dict(key=key, title=title, minutes=minutes, notes=notes, transition=transition, **kw))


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

