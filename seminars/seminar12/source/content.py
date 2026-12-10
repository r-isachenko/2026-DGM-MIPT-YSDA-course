"""Seminar 12 slide content: video diffusion models (architectures, sampling and cost, streaming).

The former ODE-sampler part is archived in archive/ode_part.py and is not built.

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
    'wan21': ['Wan 2.1 · repository', 'https://github.com/Wan-Video/Wan2.1'],
    'wan22': ['Wan 2.2 · repository', 'https://github.com/Wan-Video/Wan2.2'],
    'wandiff': ['Diffusers · Wan pipelines', 'https://huggingface.co/docs/diffusers/api/pipelines/wan'],
    'rope': ['Su et al. · RoPE · 2021', 'https://arxiv.org/abs/2104.09864'],
    'teacache': ['Liu et al. · TeaCache · 2024', 'https://arxiv.org/abs/2411.19108'],
    'df': ['Chen et al. · Diffusion Forcing · 2024', 'https://arxiv.org/abs/2407.01392'],
    'dmd': ['Yin et al. · Distribution Matching Distillation · 2023', 'https://arxiv.org/abs/2311.18828'],
    'causvid': ['Yin et al. · CausVid · 2024', 'https://arxiv.org/abs/2412.07772'],
    'selfforcing': ['Huang et al. · Self Forcing · 2025', 'https://arxiv.org/abs/2506.08009'],
    'hunyuan15': ['HunyuanVideo 1.5 · repository · 2025', 'https://github.com/Tencent-Hunyuan/HunyuanVideo-1.5'],
    'cogvideo_repo': ['CogVideo · repository', 'https://github.com/zai-org/CogVideo'],
    'songblog': ['Yang Song · score-based modeling blog · 2021', 'https://yang-song.net/blog/2021/score/'],
    'rfblog': ['Rectified flow tutorial blog · 2024', 'https://rectifiedflow.github.io/blog/2024/diffusion/'],
    'sora': ['OpenAI · Sora technical report · 2024', 'https://openai.com/index/video-generation-models-as-world-simulators/'],
    'videoldm': ['Blattmann et al. · Video LDM · 2023', 'https://arxiv.org/abs/2304.08818'],
    'schedulers': ['Diffusers · schedulers overview', 'https://huggingface.co/docs/diffusers/api/schedulers/overview'],
    'wancode': ['Wan 2.1 · model code', 'https://github.com/Wan-Video/Wan2.1/blob/main/wan/modules/model.py'],
    'cogdiff': ['Diffusers · CogVideoX pipeline', 'https://huggingface.co/docs/diffusers/api/pipelines/cogvideox'],
    'ltxdiff': ['Diffusers · LTX-Video pipeline', 'https://huggingface.co/docs/diffusers/api/pipelines/ltx_video'],
    'vace': ['Jiang et al. · VACE · 2025', 'https://arxiv.org/abs/2503.07598'],
    'vacepage': ['VACE project page', 'https://ali-vilab.github.io/VACE-Page/'],
    'framepack': ['Zhang, Agrawala · FramePack · 2025', 'https://arxiv.org/abs/2504.12626'],
    'magi1': ['Sand AI · MAGI-1 · 2025', 'https://github.com/SandAI-org/MAGI-1'],
    'skyreels2': ['SkyReels-V2 · 2025', 'https://arxiv.org/abs/2504.13074'],
    'krea': ['Krea · Krea Realtime 14B blog · 2025', 'https://www.krea.ai/blog/krea-realtime-14b'],
    'genie3': ['Google DeepMind · Genie 3 blog · 2025', 'https://deepmind.google/discover/blog/genie-3-a-new-frontier-for-world-models/'],
    'ltx2': ['Lightricks · LTX-2 repository · 2025', 'https://github.com/Lightricks/LTX-2'],
    'ltxrepo': ['LTX-Video · repository', 'https://github.com/Lightricks/LTX-Video'],
    'hunyuanrepo': ['HunyuanVideo · repository · 2024', 'https://github.com/Tencent-Hunyuan/HunyuanVideo'],
    'sfpage': ['Self Forcing project page · 2025', 'https://self-forcing.github.io/'],
    'causvidpage': ['CausVid project page · 2024', 'https://causvid.github.io/'],
    'animatediffpage': ['AnimateDiff project page · 2023', 'https://animatediff.github.io/'],
    'videoldmpage': ['Video LDM project page · 2023', 'https://research.nvidia.com/labs/toronto-ai/VideoLDM/'],
    'ediffi': ['Balaji et al. · eDiff-I · 2022', 'https://arxiv.org/abs/2211.01324'],
}

SLIDES = []


def slide(key, title, minutes, notes, transition='', **kw):
    s = dict(key=key, title=title, text=kw.pop('text', ''), eq=kw.pop('eq', []), diagram=None, extras=kw.pop('extras', []),
             figure=kw.pop('figure', None), takeaway=kw.pop('takeaway', ''), notes=notes,
             refs=kw.pop('refs', []), table=kw.pop('table', None), minutes=minutes, transition=transition)
    s.update(kw)
    SLIDES.append(s)


# =============================================================================== Map
slide('cover', 'Video diffusion\nmodels', 1,
      'Сказать: Сегодня семинар целиком про видео. Видео-модель устроена как картиночная латентная диффузия, но каждый вызов сети обрабатывает целый ролик — десятки тысяч токенов. Поэтому почти все решения в архитектурах и сэмплерах — способы уменьшить токены на вызов или вызовы на ролик. Четыре части: токены и сжатие, путь от картиночных моделей к видео-трансформерам (Wan, HunyuanVideo, CogVideoX, LTX-Video), сэмплирование и цена, потоковое видео.\n\n'
      'Показать: Части на титульном слайде.',
      'Начнём с того, что эти модели умеют сегодня.',
      text='Tokens and compression · causal 3D VAE, spacetime patches<br>Video transformers · Wan, HunyuanVideo, CogVideoX, LTX-Video<br>Sampling and cost · Streaming',
      takeaway='Seminar 12 · MIPT / YSDA<br>10 December 2026')

slide('video_demo', 'What open video models generate today', 2,
      'Сказать: Прежде чем считать токены, посмотрим, ради чего всё это. Слева — фрагмент демонстрационного ролика Wan 2.1 из официального README: много коротких клипов разных стилей. В центре — демо HunyuanVideo (13B) из её README; эту модель мы разберём по блокам. Справа — CogVideoX-5B, 6 секунд 720 × 480. Внизу шкала времени: сначала картиночные U-Net с временными слоями, с 2024 года — полные 3D-трансформеры, параллельно — потоковые каузальные модели. Порядок слайдов дальше повторяет эту историю.\n\n'
      'Вопрос: Какой из роликов дороже всего на один вызов денойзера и почему?\n\n'
      'Ответ: Самый длинный при самом высоком разрешении: число токенов растёт как кадры × высота × ширина, а внимание — как квадрат этого числа.\n\n'
      'Показать: Мелкие детали в движении — руки, лица, отражения; где ломается физика или анатомия.',
      'Из каких частей состоит любая такая модель?',
      figures=['videos/wan21_demo.mp4', 'videos/hunyuan13b_demo.mp4', 'videos/cogvideox_dog.mp4'],
      figure_labels=['Wan 2.1 (README demo, excerpt)', 'HunyuanVideo (13B, README demo)', 'CogVideoX-5B'],
      strip='diagrams/timeline.png', layout='gallery',
      takeaway='Same latent diffusion as for images, but every call processes a whole clip.', refs=['wan21', 'hunyuanrepo', 'cogvideo_repo'])

slide('pipeline_map', 'Every video model has the same five parts', 2,
      'Сказать: Прежде чем разбирать модели по одной, общая схема. Видео сжимается каузальным 3D VAE в маленький латентный ролик, латент режется на пространственно-временные патчи — получается одна длинная последовательность токенов. Трансформер предсказывает скорость (velocity); только он работает внутри цикла сэмплирования — на каждом шаге, а с CFG дважды. Условие — текст, картинка или управляющий сигнал — входит в трансформер. В конце декодер VAE возвращает пиксели. Энкодер VAE нужен при обучении и когда на входе есть кадры (image-to-video); при генерации из текста цикл стартует с шума. Числа под блоками — Wan 2.1 на 480p.\n\n'
      'Сказать: К каждой модели зададим четыре вопроса — они внизу слайда. Их достаточно, чтобы прочитать статью о любой новой видео-модели.',
      'Начнём с цены: сколько токенов в одном ролике.',
      figure='diagrams/pipeline.png', caption='Our schematic; numbers for Wan 2.1 at 480p', layout='wide',
      steps=[['Blocks', 'Which VAE, how tokens attend, how the condition enters.'],
             ['Training', 'Objective, data stages, what is frozen.'],
             ['Sampling', 'Solver, steps, guidance, time shift.'],
             ['Neighbours', 'What changes compared with the previous model.']],
      takeaway='Only the transformer is inside the sampling loop — that is where the cost is.', refs=['wan', 'sora'])

# =============================================================================== Tokens and compression
slide('tokens', 'What one video clip costs', 3,
      'Сказать: Сколько стоит один ролик. Wan 2.1 на 480p и 81 кадр — это 21 × 30 × 52 = 32 760 токенов на вызов трансформера: в 8 раз больше, чем у FLUX на 1024² (4 096), и в 64 раза больше пар для внимания. На графике то же для других моделей: у HunyuanVideo в 720p и 129 кадров почти 120 тысяч токенов. 50 шагов × 2 из-за CFG = 100 вызовов. По README Wan 1.3B требует 8.19 ГБ и делает 5 секунд 480p примерно за 4 минуты на RTX 4090. Цена ролика — токены на вызов, умноженные на вызовы на ролик; каждое решение дальше уменьшает один из множителей.\n\n'
      'Если спросят: Множитель «64×» относится к числу пар внимания в одном слое; глубина и ширина моделей разные, так что это не отношение FLOPs. У SD 1.5 нет патчей; 64 × 64 — самый детальный уровень U-Net, где стоит self-attention.',
      'Первый рычаг — сжать видео по времени ещё до диффузии.',
      figure='tokens.png', layout='visual',
      steps=[['Tokens per call', 'Wan 2.1, 480p, 81 frames: 21 × 30 × 52 = 32 760 (FLUX at 1024²: 4 096).'],
             ['Calls per clip', '50 steps × 2 with CFG = 100 transformer calls.'],
             ['Wall clock', 'Wan 1.3B, 5 s at 480p: 8.19 GB, about 4 min on one RTX 4090.']],
      display_eq=[],
      eq=[r'N=\Big(1+\frac{F-1}{4}\Big)\cdot\frac{H}{16}\cdot\frac{W}{16}\quad(\text{VAE }4\times8\times8,\ \text{patch }1\times2\times2)',
          r'\text{Wan 2.1, }832\times480,\ F=81:\quad N=21\cdot30\cdot52=32\,760'],
      details='Attention cost per layer grows as N². Token counts are arithmetic from the published VAE and patch sizes; time and memory are from the Wan 2.1 README.',
      takeaway='Clip cost = tokens per call × calls per clip; every design below reduces one of them.', refs=['wan', 'wan21'])

slide('vae3d', 'Causal 3D VAE: compress time as well', 3,
      'Сказать: Зачем видео отдельный VAE. Можно было бы взять картиночный VAE и кодировать кадры по одному — так сделал Video LDM. Две проблемы. Первая — токены: кадров в латенте столько же, сколько в видео, 81 вместо 21, то есть в 4 раза больше токенов и в 16 раз больше пар внимания. Вторая — мерцание: картиночный VAE не знает о соседних кадрах, и мелкие детали восстанавливаются чуть по-разному в каждом кадре; Video LDM пришлось дообучать декодер с временными слоями и 3D-дискриминатором. CogVideoX в таблице 1 сравнивает 2D-VAE SDXL с 3D-вариантами по метрике мерцания — L1-разнице соседних кадров.\n\n'
      'Сказать: Решение — сжимать и время. Это оригинальная схема Wan-VAE: голубые блоки уменьшают только пространство, оранжевые — пространство и время; итог 8 × 8 по пространству и 4 по времени. Ключевая деталь — каузальность: свёртка по времени дополняется только прошлыми кадрами, поэтому латентный кадр никогда не видит будущее. Отсюда правило 1 + 4k: у первого кадра нет прошлого, он кодируется один, а дальше каждые 4 новых кадра дают один латентный. 81 = 1 + 4 · 20 кадров → 21 латент, 129 = 1 + 4 · 32 → 33. Бонусы каузальности: картинка — это видео из одного кадра, и одна модель учится на картинках и видео; а длинное видео можно кодировать кусками (следующий слайд).\n\n'
      'Сказать: Числа для Wan на 480p: 81 × 480 × 832 × 3 ≈ 97 млн чисел → 21 × 60 × 104 × 16 ≈ 2.1 млн, в 46 раз меньше. Номинальное сжатие 4 · 8 · 8 · 3 / 16 = 48; чуть меньше, потому что первый кадр не сжат по времени. Так же — 4 × 8 × 8 и 16 каналов — сжимают HunyuanVideo и CogVideoX. LTX-Video сжимает в 192 раза и теряет детали — вернёмся к этому.\n\n'
      'Показать: Размерности под схемой: [1 + T, H, W, 3] → [1 + T/4, H/8, W/8, C]. Кнопка под слайдом — схема 1 + 4k: какие пиксельные кадры попадают в какой латентный.\n\n'
      'Если спросят: Почему не сжать время в 8 раз? Можно (LTX-Video так и делает), но каждый латентный кадр тогда отвечает за большее движение, и восстанавливать детали труднее — это тот же компромисс, что и по пространству.',
      'Что внутри у голубых и оранжевых блоков?',
      figure='papers/wan_vae.png', caption='Original figure: Wan Team 2025, Fig. 5 (Wan-VAE)', layout='wide',
      steps=[['Why not per frame', 'An image VAE keeps all 81 frames and flickers: each frame is coded alone.'],
             ['Causal in time', 'Pad only with past frames: a latent frame never sees the future.'],
             ['1 + T → 1 + T/4', 'Frame 0 alone, then groups of four: 81 frames → 21 latents.'],
             ['46× fewer numbers', '81 × 480 × 832 × 3 → 21 × 60 × 104 × 16 (Wan, 480p).']],
      extras=[['diagrams/frames_1p4k.png', '1 + 4k frames']],
      takeaway='Frame counts like 81 and 129 come from 1 + 4k; an image is a one-frame video.', refs=['wan', 'videoldm', 'cogvideox', 'ltx'])

slide('vae_blocks', 'Inside the causal 3D VAE', 3,
      'Сказать: Что такое каузальный блок. Возьмём обычную 3D-свёртку с ядром 3 по времени: выход для кадра t смешивает кадры t − 1, t и t + 1, то есть заглядывает в будущее (верхний ряд слева). Каузальная свёртка — та же свёртка, только оба соседа берутся из прошлого: t − 2, t − 1 и t. Технически это просто паддинг: перед видео дописывают два нулевых кадра, а после — ни одного. Отсюда сразу два следствия. Первый кадр видит только себя и нули — он кодируется как картинка, поэтому картинка — это видео из одного кадра (нижний ряд). И добавление новых кадров в конец никогда не меняет уже посчитанные латенты — видео можно кодировать кусками.\n\n'
      'Сказать: Справа энкодер Wan-VAE целиком: это стопка каузальных остаточных блоков (две каузальные свёртки и skip-соединение) с понижением разрешения между стадиями. Голубые и оранжевые блоки со схемы на прошлом слайде — это и есть понижения: первое только по пространству (2D-свёртка с шагом 2 на каждом кадре), второе и третье — по пространству и времени (плюс каузальная свёртка по времени с шагом 2). Размеры на стрелках: 81 × 480 × 832 → 81 × 240 × 416 → 41 × 120 × 208 → 21 × 60 × 104. В конце внимание — одно, внутри каждого кадра — и свёртка в 16 латентных каналов (точнее, в 32: среднее и логарифм дисперсии). Трансформера внутри VAE нет: это свёрточная сеть на 127M параметров вместе с декодером.\n\n'
      'Показать: Слева сравнить рамки ядра в первых двух рядах: красная захватывает t + 1, зелёная — нет. В нижнем ряду пунктирные «zero» — паддинг перед кадром 0.\n\n'
      'Если спросят: Почему RMSNorm, а не GroupNorm? GroupNorm усредняет и по времени, то есть подмешивает статистику будущих кадров; авторы заменили её на RMSNorm по каналам, чтобы сохранить каузальность. Это же позволило кодировать видео кусками с кэшем признаков: первый кадр, затем по 4 кадра, а каждая каузальная свёртка берёт два последних кадра предыдущего куска из кэша (рис. 6 статьи Wan — кнопка под слайдом).\n\n'
      'Если спросят: Как обучают VAE? В три стадии: сначала 2D-VAE той же структуры на картинках; затем его расширяют до 3D и учат на роликах 128 × 128 по 5 кадров с потерями L1, KL и LPIPS (веса 3, 3e-6 и 3); в конце дообучают на качественных роликах разного разрешения с GAN-потерей от 3D-дискриминатора. Декодер зеркален энкодеру; в пространственном повышении разрешения авторы вдвое уменьшили число входных каналов — минус 33% памяти на инференсе.\n\n'
      'Если спросят: А у других моделей? VAE CogVideoX устроен так же: стадии остаточных блоков, одни понижают разрешение в 2D, другие в 3D, и модулей внимания нет вовсе; обучают его на L1, LPIPS и KL, затем добавляют GAN-потерю от 3D-дискриминатора. Отдельной функции потерь против мерцания нет ни у Wan, ни у CogVideoX: мерцание у CogVideoX — метрика в таблице 1, а не потеря.',
      'Латент нужно превратить в последовательность токенов.',
      layout='focus', text='A causal block is a 3D convolution that sees only past frames; the encoder stacks them.',
      figure='diagrams/vae_blocks.png', caption='Our schematic after the Wan 2.1 code (wan/modules/vae.py) and the Wan paper, Sec. 4.1',
      extras=[['papers/wan_vae_cache.png', 'Wan: feature cache']],
      takeaway='The VAE is a causal CNN with one attention layer inside frames; the transformer starts only after it.',
      refs=['wan', 'wancode', 'cogvideox'])

slide('spacetime', 'Spacetime patches and 3D RoPE', 3,
      'Сказать: Рисунок из технического отчёта Sora: энкодер сжимает видео в латентный куб, куб режется на пространственно-временные патчи, и патчи вытягиваются в одну последовательность — как в DiT для картинок, только с осью времени. Пройдём размерности на Wan 1.3B: видео 81 × 480 × 832 × 3, после VAE 21 × 60 × 104 × 16, патчи 1 × 2 × 2 дают 21 × 30 × 52 = 32 760 токенов по 64 числа, линейный слой поднимает их до ширины 1536. Чтобы внимание знало, где токен, используется 3D RoPE: каналы каждой головы делятся на три группы, которые поворачиваются по индексу кадра, строки и столбца. В коде Wan (rope_apply) голова 128 делится как 44 / 42 / 42; у HunyuanVideo — (16, 56, 56). Скалярное произведение q·k тогда зависит только от сдвигов Δf, Δh, Δw — это позиционные ID из FLUX и Kontext плюс ось времени.\n\n'
      'Если спросят: Относительность позиции позволяет генерировать видео другой длины и разрешения, чем при обучении, хотя качество вне диапазона обучения падает; CogVideoX показывает это отдельным экспериментом.',
      'Кто с кем общается в этой последовательности? Первые видео-модели отвечали на это дёшево.',
      figure='papers/sora_patches.png', caption='Original figure: OpenAI 2024, Sora technical report', layout='wide',
      steps=[['Compress', '81 × 480 × 832 × 3 → VAE → 21 × 60 × 104 × 16.'],
             ['Patchify', '1 × 2 × 2 patches: 32 760 tokens of 64 numbers → width 1536.'],
             ['3D RoPE', 'Head channels split into frame, row and column groups.']],
      takeaway='A video is one long token sequence with (f, h, w) positions.', refs=['sora', 'wan', 'wancode', 'hunyuan', 'rope'])

# =============================================================================== From image models to video
slide('videoldm', 'First recipe: insert temporal layers into an image model', 3,
      'Сказать: Первые латентные видео-модели не учились с нуля. Video LDM берёт готовую картиночную модель (Stable Diffusion), замораживает её пространственные слои θ и вставляет между ними временные слои φ: 3D-свёртки и временное внимание. Кадры живут в батче (b·t), а временной слой переставляет оси, чтобы смотреть вдоль времени в каждой пространственной позиции. Выход смешивается с обученным коэффициентом α: в начале обучения модель — это исходная картиночная. Кнопки под слайдом: схема сэмплирования из статьи и два ролика со страницы проекта — плюшевый медведь с электрогитарой и «sks frog» с гитарой: картиночная модель, дообученная DreamBooth на одном персонаже, с теми же временными слоями. Сэмплирование — сэмплером DDIM (в статье чаще стохастический вариант, η = 1) в несколько стадий: ключевые кадры, затем интерполяция между ними, декодирование и, опционально, повышение разрешения.\n\n'
      'Показать: Перестановки осей «(b t) c h w → (b h w) t c» в зелёных блоках.\n\n'
      'Если спросят: Stable Video Diffusion берёт ту же архитектуру, но дообучает все слои, включая пространственные, и главное внимание уделяет отбору данных. Это факторизация: внимание либо внутри кадра, либо вдоль времени в одной позиции; почему это ограничение — через два слайда.',
      'Ещё радикальнее: обучать только временной модуль и подключать его к любой картиночной модели.',
      figure='papers/videoldm_block.png', caption='Original figure: Blattmann et al. 2023, Fig. 4 (Video LDM)', layout='visual',
      steps=[['Frozen θ', 'Spatial layers of a pretrained image LDM.'],
             ['Trainable φ, mixed with α', 'Temporal conv and attention; training starts from the image model.'],
             ['Sampling', 'DDIM: key frames → interpolation → decode → optional upsampler.']],
      extras=[['papers/videoldm_stack.png', 'Video LDM Fig. 5: sampling stack'], ['videos/videoldm_t2v.mp4', 'Text-to-video'], ['videos/videoldm_dreambooth.mp4', 'Personalised (DreamBooth)']],
      takeaway='Factorised video models reuse image models and add time.', refs=['videoldm', 'videoldmpage', 'svd'])

slide('animatediff', 'AnimateDiff: a plug-in motion module', 3,
      'Сказать: AnimateDiff доводит идею до конца. Картиночные слои Stable Diffusion 1.5 заморожены. При обучении (рисунок по кнопке под слайдом) сначала учат небольшой domain adapter, который впитывает артефакты видеокадров. Затем учат motion module — временной трансформер с позиционным кодированием, выходная проекция которого инициализирована нулём, так что в начале модуль ничего не меняет. Опционально MotionLoRA подстраивает движение под 20–50 роликов. Слева схема генерации: domain adapter выкидывают, а motion module вставляют в слои любой персонализированной модели того же базового SD — DreamBooth или LoRA с прошлых семинаров оживают без дообучения. Сэмплер — обычный сэмплер SD.\n\n'
      'Показать: Два ролика справа — один и тот же motion module в двух разных персонализированных моделях со страницы проекта: ToonYou (аниме) и Realistic Vision V2.0 (фото). Промпты на странице не указаны.\n\n'
      'Вопрос: Почему один модуль движения подходит и к мультяшной, и к фотореалистичной модели?\n\n'
      'Ответ: Персонализация почти не сдвигает пространство признаков базовой SD 1.5, а модуль действует только вдоль времени, поверх этих признаков; поэтому его можно вставить в любую модель того же семейства.',
      'Чего факторизованное внимание не может, и почему современные модели от него отказались?',
      figures=['papers/animatediff_inference.png', 'videos/animatediff_toonyou.mp4', 'videos/animatediff_realisticvision.mp4'],
      figure_labels=['Guo et al. 2023, Fig. 2: inference', 'Motion module + ToonYou', 'Motion module + Realistic Vision'],
      layout='gallery',
      question='Why can one motion module animate both a cartoon model and a photo model?',
      observation='Personalised models keep the feature space of base SD 1.5; the module acts only across frames, so it plugs into any of them.',
      extras=[['papers/animatediff_train.png', 'AnimateDiff Fig. 3: three training stages']],
      takeaway='Motion can be learned once and plugged into many image models.', refs=['animatediff', 'animatediffpage'])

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

# =============================================================================== Video transformers
slide('wan_arch', 'Wan 2.1: the whole model', 3,
      'Сказать: Оригинальная схема Wan. Видео кодируется Wan-VAE в латент, к нему добавляется шум. N блоков DiT предсказывают velocity — модель обучена flow matching (rectified flow) с t из logit-normal распределения, то есть та же ODE, что у картиночных flow-моделей. Текст кодирует umT5 (многоязычный T5), и он входит в каждый блок через cross-attention. Время t подаётся отдельно. В конце Wan-VAE декодирует латент обратно в кадры. Две открытые модели: 1.3B (30 блоков, ширина 1536) и 14B (40 блоков, ширина 5120). Сэмплирование в diffusers: UniPC, 50 шагов, CFG 5, flow_shift 3 на 480p и 5 на 720p.\n\n'
      'Показать: Пунктирная рамка «Diffusion Process» — это то, что повторяется на каждом шаге сэмплера; VAE и umT5 работают один раз.\n\n'
      'Если спросят: Официальный README для T2V 1.3B советует другое: sample_shift 8–12 и guidance 6. Значения сдвига эмпирические и зависят от реализации.',
      'Посмотрим, что эта модель умеет.',
      figure='papers/wan_arch.png', caption='Original figure: Wan Team 2025, Fig. 9', layout='wide',
      steps=[['Run once', 'Wan-VAE and umT5: encoder before, decoder after the loop.'],
             ['Run every step', r'30 or 40 DiT blocks predict the velocity \(v(x_t,t,c)\).'],
             ['Train and sample', 'Flow matching, logit-normal t. UniPC, 50 steps, CFG 5.']],
      takeaway='Only the DiT runs inside the sampling loop.', refs=['wan', 'wan21', 'wandiff'])

slide('wan_examples', 'Wan 2.1: styles and text in the frame', 2,
      'Сказать: Два фрагмента демо-ролика из README Wan 2.1. Слева — один и тот же генератор в разных стилях: кинематографичный кадр, тушь, аниме, 3D-анимация. Справа — текст в кадре: Wan пишет надписи на китайском и английском. Это прямое следствие текстового энкодера: umT5 многоязычный, и на прошлом слайде панда держала табличку «Wan2.1».\n\n'
      'Показать: Надписи «新年快乐» и «Spring» справа — буквы складываются из облаков и листьев.\n\n'
      'Если спросят: Это отобранный авторами демо-ролик, а не случайные выборки; промпты в README не приведены.',
      'Заглянем внутрь одного блока.',
      figures=['videos/wan21_styles.mp4', 'videos/wan21_text.mp4'],
      figure_labels=['Wan 2.1 README demo, 0:36–0:48: styles', 'Wan 2.1 README demo, 0:51–1:00: text and effects'],
      layout='gallery',
      takeaway='One model covers many styles and writes legible text in two languages.', refs=['wan21'])

slide('wan_block', 'Inside a Wan block', 3,
      'Сказать: Блок Wan простой. Self-attention по всем видео-токенам с 3D RoPE. Затем cross-attention: запросы из видео (V-tokens), ключи и значения — токены текста (T-tokens); текст не входит в общую последовательность, в отличие от MMDiT во FLUX и HunyuanVideo. Затем FFN. Время t превращается одной общей MLP в шесть векторов модуляции: (shift, scale, gate) для self-attention и столько же для FFN. Cross-attention временем не модулируется. MLP общая для всех блоков, а каждый блок добавляет к её выходу свой обучаемый набор смещений. В коде это одна строка: (modulation + e).chunk(6). Это adaLN из DiT: время меняет нормировку, а не добавляется к токенам.\n\n'
      'Показать: Стрелка от MLP времени входит в блок сбоку; T-tokens входят только в cross-attention.\n\n'
      'Если спросят: По статье общая MLP экономит около 25% параметров по сравнению с отдельной MLP модуляции в каждом блоке, без потери качества (абляция в разделе 4.7 статьи Wan; кривые потерь — рис. 16, кнопка под слайдом).',
      'Как такую модель обучают?',
      figure='papers/wan_block.png', caption='Original figure: Wan Team 2025, Fig. 10', layout='portrait',
      steps=[['Self-attention', 'All video tokens, full 3D, with 3D RoPE.'],
             ['Cross-attention', 'Video queries; umT5 text as keys and values.'],
             ['Time modulation', 'Shared MLP → 6 vectors: (shift, scale, gate) for self-attention and for the FFN; each block adds a learned bias.']],
      eq=[r'\mathrm{adaLN}(\mathbf h)=\big(1+\gamma(t)\big)\odot\mathrm{LN}(\mathbf h)+\beta(t)',
          r'\mathbf h\leftarrow\mathbf h+\alpha(t)\odot F\big(\mathrm{adaLN}(\mathbf h)\big)'],
      extras=[['papers/wan_adaln_ablation.png', 'Wan Fig. 16: shared adaLN ablation']],
      takeaway='Wan: full 3D self-attention + text cross-attention + adaLN time.', refs=['wan', 'wancode'])

slide('train_recipe', 'One training recipe: images first, then video', 3,
      'Сказать: Как обучают такие модели — почти одинаково. VAE и текстовый энкодер заморожены, учится только трансформер. Потеря — flow matching: зашумляем латент по прямой x_t = (1 − t)x₀ + tε и учим предсказывать скорость ε − x₀; t берут из logit-normal распределения, чтобы чаще учиться на средних уровнях шума. Главное — расписание данных. У Wan 2.1: сначала текст-в-картинку на 256 px, затем совместно картинки и 5-секундные видео на 192 px, затем 480 px и 720 px. Картинки дешёвые и учат композиции и текстовому соответствию, видео — движению; каузальный VAE позволяет одной модели видеть и то и другое. HunyuanVideo делает то же: сначала картинки, затем картинки вместе с видео с ростом разрешения и длины, в конце дообучение на отобранных роликах. CogVideoX кладёт в один батч картинки и ролики разной длины (Frame Pack, кнопка под слайдом). Отдельная часть рецепта — подписи: ролики заново подписывают подробными описаниями (у CogVideoX для этого целый конвейер, рис. 7 статьи), а на генерации короткий запрос пользователя переписывает LLM, чтобы он был похож на обучающие подписи (HunyuanVideo, раздел 4.6). Контраст — Video LDM и AnimateDiff: они замораживают готовую картиночную модель и учат только временные слои.\n\n'
      'Если спросят: В статье Wan эта схема описана для 14B; 1.3B обучается похожим образом.',
      'Обученную модель можно дообучить на новую задачу, не трогая сэмплер. Пример — image-to-video.',
      figure='diagrams/train_recipe.png', caption='Our schematic after the Wan 2.1, HunyuanVideo and CogVideoX papers', layout='wide',
      steps=[['Frozen', 'VAE and text encoder; only the DiT is trained.'],
             ['Curriculum', 'Images at 256 px → images + video at 192, 480, 720 px.'],
             ['Mixed batches', 'CogVideoX packs images and clips of different lengths together.'],
             ['Captions', 'Dense re-captioning for training; an LLM rewrites the user prompt at inference.']],
      extras=[['papers/cogvideox_framepack.jpg', 'CogVideoX Fig. 6: Frame Pack']],
      takeaway='An image is a one-frame video: the causal VAE lets one model learn from both.', refs=['wan', 'hunyuan', 'cogvideox', 'videoldm'])

slide('i2v', 'Image-to-video: condition on the first frame', 3,
      'Сказать: Для image-to-video Wan не меняет блоки. Первый кадр плюс нулевые кадры кодируется тем же VAE в латент, к нему добавляется маска «какие кадры даны», и всё это конкатенируется с шумным латентом по каналам: 16 + 16 + 4 = 36. Дополнительно CLIP-признаки картинки идут через отдельное (decoupled) cross-attention рядом с текстом. Первый кадр модель видит как чистое свидетельство, а движение достраивает сама. Это ещё одна стадия дообучения той же модели; сэмплер не меняется. Тот же приём с двумя кадрами — первым и последним — даёт модель Wan 2.1 FLF2V-14B. Примеры image-to-video — на следующем слайде.\n\n'
      'Если спросят: Маска на 4 канала потому, что один латентный кадр соответствует четырём пиксельным; маска 81 кадра укладывается в 4 × 21.',
      'Посмотрим, как это выглядит.',
      figure='papers/wan_i2v.png', caption='Original figure: Wan Team 2025, Fig. 18', layout='wide',
      steps=[['Concatenate', 'Noisy latent + first-frame latent + mask: 36 channels.'],
             ['Image tokens', 'CLIP features via decoupled cross-attention.'],
             ['Same sampler', 'Only the input changes; the sampler does not.'],
             ['First and last frame', 'Wan 2.1 FLF2V-14B conditions on both ends of the clip.']],
      takeaway='Conditioning changes the inputs, not the sampler.', refs=['wan', 'wan21', 'ltxrepo'])

slide('i2v_examples', 'Image-to-video in practice', 1,
      'Сказать: Три примера image-to-video из README LTX-Video. В каждом ролике первый кадр — данная картинка, а движение модель придумывает сама: девушка за диджейским пультом, дети машут рукой, камера едет вместе с машиной. Механизм тот же, что на прошлом слайде: картинка входит как условие, сэмплер не меняется.\n\n'
      'Показать: Первый кадр каждого ролика и то, как сохраняются лица и одежда при движении.\n\n'
      'Если спросят: Это LTX-Video, а не Wan: в README Wan 2.1 отдельных примеров image-to-video нет. Входные картинки в README LTX не приведены.',
      'Любое условие — это ещё один вход. VACE доводит эту идею до конца.',
      text='The given image is the first frame; the model invents the motion.',
      figures=['videos/ltx_i2v.mp4', 'videos/ltx_i2v_2.mp4', 'videos/ltx_i2v_3.mp4'],
      figure_labels=['LTX-Video I2V example 1', 'LTX-Video I2V example 3', 'LTX-Video I2V example 4'],
      layout='gallery',
      takeaway='Image-to-video keeps the picture and adds only the motion.', refs=['ltxrepo'])

slide('vace', 'VACE: control and editing through one interface', 3,
      'Сказать: Image-to-video — частный случай общей идеи: условие — это дополнительный вход. VACE доводит её до конца. Любая задача — генерация по референсу, управление по позе или глубине, inpainting и outpainting, редактирование — записывается в одном формате, Video Condition Unit: текст, контекстные кадры и маски. Маска делит кадры на две части — что сохранить и что изменить, — и обе кодируются тем же VAE в контекстные токены. Эти токены обрабатывает Context Adapter: копии части блоков DiT, выходы которых добавляются к замороженным блокам основной модели — та же идея, что ControlNet для картинок. Базовые модели — LTX-Video и Wan T2V 14B; в README Wan 2.1 есть VACE-1.3B и VACE-14B. Сэмплер не меняется.\n\n'
      'Показать: Кнопки под слайдом — ролики со страницы проекта: перерисовка видео с сохранением позы (слева исходное видео, справа результат), outpainting (из центрального кадра со скрипачкой — целый оркестр) и генерация по референсам (портрет и сумка во вставке слева сверху).\n\n'
      'Вопрос: Почему адаптер добавляют к замороженной модели, а не дообучают её целиком?\n\n'
      'Ответ: Так основная модель сохраняет качество генерации из текста, а одна база работает и с адаптером, и без него; это тот же аргумент, что у ControlNet.',
      'Wan — один из вариантов. Посмотрим, как сделали другие крупные модели.',
      figure='papers/vace_overview.png', caption='Original figure: Jiang et al. 2025, Fig. 3 (VACE)', layout='wide',
      steps=[['One input format', 'Every task is text + context frames + masks: the Video Condition Unit.'],
             ['Context tokens', 'The mask splits frames into parts to keep and parts to change; the same VAE encodes both.'],
             ['Context adapter', 'Copies of DiT blocks add their outputs to the frozen Wan blocks — the ControlNet idea for video.']],
      extras=[['videos/vace_pose.mp4', 'Pose-preserving re-render'], ['videos/vace_outpainting.mp4', 'Outpainting'], ['videos/vace_reference.mp4', 'Reference to video']],
      takeaway='Reference, control and inpainting are one model with different context inputs.', refs=['vace', 'vacepage', 'wan21'])

slide('hunyuan', 'HunyuanVideo: one 13B model, text as tokens', 3,
      'Сказать: Общая схема HunyuanVideo (13B) — тот же скелет: каузальный 3D VAE, шум, трансформер, декодер. Отличие — как входит текст: его кодирует мультимодальная LLM, и текстовые токены (зелёные) идут в трансформер вместе с видео-токенами (оранжевые). Внутри трансформер устроен как FLUX: первые 20 блоков двухпотоковые — у текста и видео свои нормировки, модуляции и MLP, но внимание общее по склеенной последовательности; следующие 40 блоков однопотоковые — один обычный трансформер. Время и pooled-признаки CLIP-L складываются в вектор модуляции. Обучение — flow matching: сначала картинки, затем картинки вместе с видео. Сэмплер — Эйлер первого порядка, 50 шагов, сдвиг 7; guidance дистиллирован в модель, поэтому на шаг нужен один вызов, а не два (авторы сообщают ускорение около 1.9×).\n\n'
      'Показать: Кнопки под слайдом: рисунок 8 (блоки) и рисунок 9 (LLM вместо T5).\n\n'
      'Если спросят: LLM лучше понимает длинные описания, но её внимание каузальное, поэтому поверх стоит небольшой двунаправленный token refiner.',
      'Ещё один вариант — CogVideoX: одна последовательность с самого начала.',
      figure='papers/hunyuan_overview.png', caption='Original figure: Kong et al. 2024, Fig. 5', layout='wide',
      steps=[['Dual → single stream', '20 blocks with separate text and video weights, then 40 shared blocks.'],
             ['Text', 'MLLM tokens join the attention; pooled CLIP-L and time modulate.'],
             ['Train and sample', 'Flow matching. Euler, 50 steps, shift 7, guidance distilled.']],
      extras=[['papers/hunyuan_backbone.png', 'Fig. 8: backbone and blocks'], ['papers/hunyuan_text.png', 'Fig. 9: MLLM text encoder'], ['videos/hunyuan13b_demo.mp4', 'README demo']],
      takeaway='MMDiT for video: separate weights first, then one shared stream.', refs=['hunyuan', 'hunyuanrepo'])

slide('cogvideox', 'CogVideoX: one sequence and expert AdaLN', 3,
      'Сказать: CogVideoX склеивает текстовые и видео-токены в одну последовательность и делает полное 3D-внимание по ней — без двухпотоковой стадии. Но статистики текста и видео очень разные, поэтому у них разные модуляции: Text Expert AdaLN и Vision Expert AdaLN, обе управляются временем t. Остальные веса общие. Внизу — 3D causal VAE (4 × 8 × 8) и T5 как текстовый энкодер. Важное отличие в обучении: CogVideoX — диффузионная модель с v-предсказанием и нулевым конечным SNR, а не flow matching. В diffusers она сэмплируется своим DDIM-планировщиком, 50 шагов, CFG 6. 5B-модель — 42 блока ширины 3072; открытая 1.0 генерирует 49 кадров 720 × 480.\n\n'
      'Показать: Розовые кружки γ, α, β слева для текста и справа для видео.',
      'Сравним три способа ввести текст рядом.',
      figure='papers/cogvideox_arch.png', caption='Original figure: Yang et al. 2024, Fig. 3', layout='portrait',
      steps=[['One sequence', 'Text and video tokens concatenated; 3D full attention.'],
             ['Expert AdaLN', 'Separate time modulation for text and vision; other weights shared.'],
             ['Why full attention', 'Separate spatial and temporal attention must pass motion implicitly; the authors found it unstable.'],
             ['Training', 'v-prediction with zero terminal SNR: a diffusion model, not flow matching.']],
      extras=[['videos/cogvideox_a.mp4', 'README sample 1'], ['videos/cogvideox_b.mp4', 'README sample 2']],
      takeaway='Shared weights, separate normalisation per modality.', refs=['cogvideox', 'cogdiff', 'cogvideo_repo'])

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
      'Что даёт такое сжатие на практике?',
      figure='papers/ltx_pipeline.png', caption='Original figure: HaCohen et al. 2024, Fig. 2', layout='wide',
      steps=[['32 × 32 × 8 VAE', '128 channels: 6 144 tokens for 121 frames at 768 × 512.'],
             ['Text', 'T5 via cross-attention: the authors found it better than MMDiT.'],
             ['Latent → pixels', 'The decoder is trained as a denoiser and performs the last step.']],
      extras=[['papers/ltx_decoder.png', 'LTX-Video Fig. 4: denoising decoder']],
      takeaway='Fewer tokens via the VAE; the decoder recovers the detail.', refs=['ltx', 'ltxdiff'])

slide('ltx_examples', 'LTX-Video: text-to-video examples', 1,
      'Сказать: Три ролика text-to-video из репозитория LTX-Video: портрет, горная река, город сверху. Это модель с самым сильным сжатием в нашем обзоре — 1 : 192 и всего 6 144 токена на 121 кадр, — а лица, вода и мелкие окна домов остаются различимыми: детали дорисовывает денойзящий декодер.\n\n'
      'Показать: Мелкие детали — глаза и волосы слева, блики на воде, окна небоскрёбов.\n\n'
      'Если спросят: В репозитории это GIF 384 × 256, то есть уменьшенные копии; промпты к ним в нынешнем README не приведены.',
      'Следующий шаг в этом направлении сделали Wan 2.2 и HunyuanVideo 1.5.',
      text='Clips from the LTX-Video repository (stored there as 384 × 256 GIFs).',
      figures=['videos/ltx_t2v_a.mp4', 'videos/ltx_t2v_b.mp4', 'videos/ltx_t2v_c.mp4'],
      figure_labels=['Portrait', 'Mountain river', 'City from above'],
      layout='gallery',
      takeaway='Few tokens, yet faces and textures survive: the decoder restores detail.', refs=['ltxrepo', 'ltx'])

slide('compress_more', 'The next step: compress harder, upsample later', 3,
      'Сказать: После перехода на полное 3D-внимание главный рычаг снова — число токенов. Слева таблица из README Wan 2.2: их VAE сжимает 4 × 16 × 16 при 48 каналах — в 4 раза сильнее по пространству, чем VAE Wan 2.1, при сопоставимом качестве восстановления (PSNR, SSIM), а с патчами модели TI2V-5B — 4 × 32 × 32, как у LTX-Video. Это плотная модель на 5B, без экспертов; по README она делает 5 секунд 720p при 24 кадрах в секунду меньше чем за 9 минут на одной потребительской видеокарте и запускается на GPU с 24 ГБ. Справа HunyuanVideo 1.5: 8.3B вместо 13B, VAE со сжатием 16× по пространству и 4× по времени, разреженное внимание SSTA. Финальное разрешение даёт отдельная сеть супер-разрешения за несколько шагов — до 1080p. Тот же каскад, что в Video LDM: сгенерировать дёшево, затем повысить разрешение.\n\n'
      'Показать: Кнопки под слайдом — три ролика HunyuanVideo 1.5 из README: два из раздела про следование инструкциям (женщина в стиле ретро-плёнки, чертёж, превращающийся в офис) и пример с диджеем.\n\n'
      'Если спросят: Почему не сжать ещё сильнее? Каждый токен тогда отвечает за больший кусок видео, и VAE теряет детали; LTX-Video компенсирует это декодером-денойзером, HunyuanVideo 1.5 — сетью супер-разрешения.',
      'Сведём все модели в одну таблицу.',
      figures=['papers/wan22_vae.png', 'papers/hunyuan15_dit.png'],
      figure_labels=['Wan 2.2 README: Wan2.2-VAE (4 × 16 × 16, 48 ch) versus other video VAEs', 'HunyuanVideo 1.5 README: DiT architecture'], layout='wide',
      steps=[['Wan 2.2 TI2V-5B', 'VAE 4 × 16 × 16; 4 × 32 × 32 with patches: 720p at 24 fps on one 24 GB GPU.'],
             ['HunyuanVideo 1.5', '8.3B instead of 13B; VAE 16× in space, 4× in time; sparse attention.'],
             ['Upsample later', 'A few-step super-resolution network brings the result to 1080p.']],
      extras=[['videos/hunyuan15_a.mp4', 'HunyuanVideo 1.5 · 1'], ['videos/hunyuan15_b.mp4', 'HunyuanVideo 1.5 · 2'], ['videos/hunyuan15_dj.mp4', 'HunyuanVideo 1.5 · 3']],
      takeaway='After full attention, the main lever is the token count again.', refs=['wan22', 'hunyuan15'])

slide('model_table', 'Same skeleton, three choices', 3,
      'Сказать: Все модели — один скелет: каузальный 3D VAE, трансформер по видео-токенам, декодер VAE. Различаются тремя выборами: как сжимают видео (это задаёт число токенов), как токены видят друг друга (факторизованное или полное внимание) и как входит текст (cross-attention или одна последовательность). Читайте по столбцам. Строка LTX с её 1:192 — повод спросить: что ещё меняет число токенов? Оказывается, и сетку сэмплера.\n\n'
      'Сказать: Мост. Мы сократили токены архитектурой. Теперь посмотрим, что происходит в цикле сэмплирования.',
      'Как устроен сам цикл сэмплирования?',
      layout='standard', text='Every model: causal 3D VAE → transformer over video tokens → VAE decoder.',
      table=[['Model', 'VAE (t × h × w, ch)', 'Text enters via', 'Video attention', 'Size'],
             ['Video LDM, AnimateDiff · 2023', 'image VAE, per frame', 'CLIP · cross-attention', 'spatial + temporal', 'SD U-Net'],
             ['CogVideoX-5B · 2024', '4 × 8 × 8, 16', 'T5 · one sequence', 'full 3D', '42 × 3072'],
             ['HunyuanVideo · 2024', '4 × 8 × 8, 16', 'MLLM · one sequence', 'full 3D, dual → single', '13B'],
             ['LTX-Video · 2024', '8 × 32 × 32, 128', 'T5 · cross-attention', 'full 3D', '1.9B'],
             ['Wan 2.1 · 2025', '4 × 8 × 8, 16', 'umT5 · cross-attention', 'full 3D', '1.3B, 14B']],
      takeaway='Compression sets the token count; attention and text injection set what each token can see.',
      refs=['videoldm', 'cogvideox', 'hunyuan', 'ltx', 'wan'])

# =============================================================================== Sampling and cost
slide('sampling_loop', 'Sampling in one slide', 2,
      'Сказать: Всё, что нужно о сэмплере для видео. Модели обучены flow matching: трансформер предсказывает скорость v, а генерация — это интегрирование ODE от шума (t = 1) к данным (t = 0). Один шаг — шаг Эйлера вдоль предсказанной скорости; для диффузионных моделей это тот же шаг, что DDIM. Решатели второго порядка (DPM-Solver++, UniPC) используют предыдущий вызов, чтобы точнее экстраполировать, но цена шага та же — один вызов. Guidance без классификатора смешивает условную и безусловную скорость, поэтому на шаг нужны два вызова. Итого четыре ручки: число шагов, сетка времени, масштаб guidance и решатель. Дальше — какие значения ручек выбирают реальные модели, а затем как сократить число вызовов дистилляцией.\n\n'
      'Показать: Схема слева: текстовый энкодер и декодер работают один раз, трансформер — steps раз, с CFG вдвое больше; справа три рычага.\n\n'
      'Если спросят: Подробный разбор решателей на точной игрушечной модели — в необязательном приложении ноутбука.',
      'Посмотрим, какие значения ручек выбирают реальные модели.',
      figure='diagrams/call_budget.png', layout='visual',
      steps=[['One step', 'Move along the predicted velocity: Euler, the same step as DDIM.'],
             ['Guidance', 'Two transformer calls per step: conditional and unconditional.'],
             ['Four knobs', 'Steps, time grid, guidance scale, solver.']],
      display_eq=[r"\mathbf x_{t'}=\mathbf x_t+(t'-t)\,\mathbf v_\theta(\mathbf x_t,t,c)"],
      eq=[r"\mathbf x_{t'}=\mathbf x_t+(t'-t)\,\mathbf v_\theta(\mathbf x_t,t,c),\qquad t'<t",
          r"\tilde{\mathbf v}=\mathbf v_\theta(\mathbf x_t,t,\varnothing)+w\,\big(\mathbf v_\theta(\mathbf x_t,t,c)-\mathbf v_\theta(\mathbf x_t,t,\varnothing)\big)"],
      details='Time t = 1 is pure noise and t = 0 is data. With guidance, the guided velocity replaces v in the step, at the price of a second call; guidance distillation trains the model to return it in one call.',
      takeaway='Calls per clip = steps × (2 with guidance); the next slides turn each knob.', refs=['fm', 'cfg', 'ddim'])

slide('video_sampling', 'How video models are sampled', 4,
      'Сказать: Соберём, как сэмплируют реальные модели. CogVideoX — диффузионная модель с v-предсказанием, в diffusers свой DDIM, 50 шагов, CFG 6. HunyuanVideo — Эйлер, 50 шагов, сдвиг 7, а guidance дистиллирован: один вызов на шаг. Wan 2.1 — UniPC, 50 шагов, CFG 5, сдвиг 3–5. LTX-Video — Эйлер; в статье 20 шагов, в diffusers по умолчанию 50 и CFG 3. Порядок решателя почти везде первый или второй: в видео сначала экономят на guidance и сетке.\n\n'
      'Про столбец Shift: сдвиг сетки времени t ↦ αt / (1 + (α − 1)t) уводит шаги к шуму, где решаются композиция и движение. Чем больше токенов и чем меньше шагов, тем больше сдвиг; значения подбирают на глаз.\n\n'
      'Вопрос: Сколько вызовов трансформера стоит один ролик Wan и один ролик HunyuanVideo?\n\n'
      'Ответ: Wan: 50 шагов × 2 из-за CFG = 100. HunyuanVideo: 50, потому что guidance дистиллирован в модель — авторы сообщают ускорение около 1.9×.',
      'Как сократить число вызовов сильнее, чем позволяет сетка?',
      layout='standard', text='Defaults from the papers and the diffusers pipelines.',
      table=[['Model', 'Trained as', 'Solver', 'Steps', 'Guidance', 'Shift'],
             ['CogVideoX', 'v-prediction', 'DDIM', '50', 'CFG 6', '—'],
             ['HunyuanVideo', 'flow matching', 'Euler', '50', 'distilled: 1 call', '7 (17 below 20 steps)'],
             ['Wan 2.1', 'flow matching', 'UniPC', '50', 'CFG 5: 2 calls', '3 at 480p, 5 at 720p'],
             ['LTX-Video', 'rectified flow', 'Euler', '20–50', 'CFG 3: 2 calls', 'grows with tokens']],
      question='How many transformer calls does one Wan clip cost, and one HunyuanVideo clip?',
      observation='Wan: 50 steps × 2 for CFG = 100. HunyuanVideo: 50, because guidance is distilled into the model (about 1.9× faster).',
      takeaway='In video the first saving is guidance, then the grid; solver order comes last.', refs=['hunyuan', 'cogdiff', 'wandiff', 'ltxdiff'])

slide('fewer_calls', 'Three ways to pay for fewer calls', 3,
      'Сказать: Сетка и решатель позволяют сократить шаги до 20–30. Дальше меняют саму модель. Первое — дистилляция guidance: модель учат сразу выдавать результат CFG, масштаб подаётся как вход. Один вызов на шаг вместо двух; HunyuanVideo сообщает ускорение около 1.9×. Второе — дистилляция шагов: студент делает 4–12 шагов вместо 50. Так сделаны дистиллированные LTX-Video (8 шагов или меньше, без CFG) и HunyuanVideo 1.5 (8 или 12 шагов; на RTX 4090 ролик за 75 секунд), а CausVid, о котором речь дальше, — это дистилляция шагов плюс каузальность. Третье — каскад: сгенерировать маленькое видео и повысить разрешение моделью на несколько шагов.\n\n'
      'Вопрос: Почему дистилляция guidance не меняет решатель?\n\n'
      'Ответ: Она меняет то, что возвращает один вызов: сразу смешанную скорость. Решатель делает те же шаги.',
      'Wan 2.2 добавил ещё один рычаг: разные сети для разных уровней шума.',
      figure='diagrams/fewer_calls.png', layout='visual',
      steps=[['Guidance distillation', 'One call per step instead of two: HunyuanVideo reports about 1.9× speed-up.'],
             ['Step distillation', '4–12 steps instead of 50: distilled LTX-Video and HunyuanVideo 1.5, CausVid.'],
             ['Cascade', 'Generate small, then upsample with a few-step model.']],
      takeaway='Distillation changes the model so that the sampler has less to do.', refs=['hunyuan', 'ltxrepo', 'hunyuan15'])

slide('wan22', 'Wan 2.2: experts for high and low noise', 3,
      'Сказать: В Wan 2.2 A14B две сети по 14 миллиардов параметров. На ранних шагах работает эксперт для высокого шума — композиция и движение, на поздних — эксперт для низкого шума — детали. Момент переключения задан через SNR. На оси графика — логарифм SNR: он равен нулю при t = T/2 и минимален при t = T. Порог t_moe стоит там, где log-SNR равен половине минимума; при большем t работает эксперт высокого шума, при меньшем — низкого. Всего 27B параметров, но на каждом вызове работает один эксперт, поэтому шаг стоит как у 14B. В diffusers порог задаётся boundary_ratio: 0.875 для T2V и 0.9 для I2V. Идея экспертов по уровням шума — из eDiff-I; похожа на базу и refiner в SDXL, только внутри одного цикла сэмплирования.\n\n'
      'Показать: Кнопки под слайдом: схема MoE и кривые валидационной потери (MoE ниже Wan 2.1 и вариантов с одним заменённым экспертом).\n\n'
      'Если спросят: MoE только у моделей A14B; TI2V-5B — обычная плотная модель с более сильным VAE (4 × 16 × 16).',
      'Что из этого реально запустить и на какой видеокарте?',
      figure='papers/wan22_snr.png', caption='Original figure: Wan 2.2 README (SNR switch point)', layout='portrait',
      steps=[['High-noise expert', 'Early steps: layout and motion.'],
             ['Low-noise expert', 'Late steps: detail. Switch where log-SNR reaches half of its minimum.'],
             ['Cost per call', 'One 14B expert active, 27B in total.']],
      extras=[['papers/wan22_moe.png', 'MoE architecture'], ['papers/wan22_loss.png', 'Validation loss'], ['videos/wan22_demo.mp4', 'README demo']],
      takeaway='Different noise levels can use different networks at the same cost per call.', refs=['wan22', 'ediffi'])

slide('what_runs_where', 'What runs on which GPU', 2,
      'Сказать: Чтобы закончить с ценой — что из этого реально запустить. Все числа из README моделей и получены при разных настройках, поэтому строго сравнивать их нельзя; важен порядок величин. Wan 1.3B — 8 ГБ и около 4 минут на RTX 4090. CogVideoX-5B — от 5 ГБ со всеми оптимизациями diffusers и около 90 секунд на H100. Исходной HunyuanVideo для 720p нужно 60 ГБ. HunyuanVideo 1.5 с дистилляцией шагов — 75 секунд на RTX 4090. Дистиллированная LTX-Video 13B — HD-ролик за 10 секунд на H100.\n\n'
      'Показать: Кнопка под слайдом — таблица времени и памяти Wan 2.1 по разным GPU.\n\n'
      'Если спросят: Выгрузка модели в CPU и квантизация экономят память ценой времени; дистилляция экономит и то и другое, но требует обучения.',
      'Последняя тема: как генерировать видео потоком, а не целым клипом.',
      layout='standard', text='Numbers from the model READMEs; settings differ, so compare orders of magnitude.',
      table=[['Model', 'Output', 'GPU memory', 'Time'],
             ['Wan 2.1 T2V-1.3B', '480p, 5 s', '8.19 GB', 'about 4 min, RTX 4090'],
             ['Wan 2.2 TI2V-5B', '720p, 5 s', '24 GB', '< 9 min, consumer GPU'],
             ['CogVideoX-5B', '480p, 6 s', '≥ 5 GB, optimised', 'about 90 s, H100'],
             ['HunyuanVideo (13B)', '720p, 5 s', '60 GB', '—'],
             ['HunyuanVideo 1.5 (8.3B)', '480p, distilled', '≥ 14 GB, offload', '75 s, RTX 4090'],
             ['LTX-Video 13B distilled', 'HD', '—', '10 s, H100']],
      extras=[['papers/wan_comp_effic.jpg', 'Wan 2.1 per GPU']],
      takeaway='Offloading and quantisation trade time for memory; distillation trades training for both.',
      refs=['wan21', 'wan22', 'cogvideo_repo', 'hunyuanrepo', 'hunyuan15', 'ltxrepo'])

# =============================================================================== Streaming
slide('stream_why', 'Why a bidirectional model cannot stream', 2,
      'Сказать: Все модели до сих пор генерировали клип целиком: каждый кадр смотрит на все кадры, поэтому ничего нельзя показать, пока не закончены все 50 шагов. Сверху рисунок из CausVid: двунаправленному учителю нужно 219 секунд на 128 кадров, и всё это время пользователь ждёт. Каузальный студент показывает первый кадр через 1.3 секунды и дальше генерирует 9.4 кадра в секунду. Снизу наша схема, что для этого нужно. Первое — каузальность: кусок видео смотрит только на прошлое, поэтому ключи и значения прошлых кусков можно хранить в KV-кэше и не пересчитывать (кадрово-каузальная маска со слайда про внимание). Второе — мало шагов: 4 на кусок вместо 50 на весь клип.\n\n'
      'Показать: Красная черта в конце верхней полосы и зелёная — после первого куска.',
      'Как получить такую модель из двунаправленного учителя?',
      figures=['papers/causvid_teaser.jpg', 'diagrams/stream_timeline.png'],
      figure_labels=['CausVid, Fig. 1: 219 s versus 1.3 s to the first frame', 'Causal chunks with a KV cache (our schematic)'],
      layout='paper_rows',
      extras=[['papers/causvid_causal.jpg', 'CausVid Fig. 5: causal attention']],
      takeaway='Streaming needs two things: no look-ahead and very few steps.', refs=['causvid'])

slide('causvid', 'CausVid: a causal few-step student', 4,
      'Сказать: CausVid берёт двунаправленную модель учителем и учит каузального студента в два этапа. Верхняя полоса — инициализация: учитель решает ODE, и студент регрессией учится повторять результат; у разных кадров при этом разный уровень шума. Нижняя полоса — дистилляция через DMD. DMD — дистилляция через сопоставление распределений; подробно она будет на лекции, здесь нужна одна мысль. Студент генерирует ролик, мы его зашумляем и спрашиваем две диффузионные модели, куда его сдвинуть: замороженный учитель знает score настоящих данных, вторая модель, дообучаемая на выходах студента, — score его сэмплов. Разность двух score — направление, в котором распределение студента приближается к данным. Парный настоящий ролик не нужен. Асимметрия: учитель двунаправленный, студент каузальный. Итог — 4 шага на кусок (в статье кусок — 5 латентных кадров; в открытом коде на основе Wan — 3), 9.4 кадра в секунду и 1.3 секунды до первого кадра на H100.\n\n'
      'Показать: Кнопки под слайдом: схема DMD из исходной статьи и ролики со страницы проекта — двунаправленный учитель за 50 шагов и CausVid за 4 шага на одном промпте, а также 30-секундный ролик CausVid. У студента заметно насыщеннее цвета; в длинном ролике стаканчик кофе пропадает и возвращается — пример дрейфа.\n\n'
      'Вопрос: Что нужно в архитектуре, чтобы прошлые кадры можно было не пересчитывать?\n\n'
      'Ответ: Кадрово-каузальное внимание — последняя матрица на слайде про внимание. Тогда ключи и значения прошлых кадров хранятся в KV-кэше.',
      'Остаётся проблема: на обучении студент видит одно, на генерации — другое. Посмотрим, к чему это приводит.',
      figure='papers/causvid_method.png', caption='Original figure: Yin et al. 2024, Fig. 6 (CausVid)', layout='portrait',
      steps=[['Initialise', 'Regress the teacher’s ODE outputs; every chunk has its own noise level.'],
             ['Distil (DMD)', 'Two diffusion models score the noised student sample: one knows real data, one the student. Their difference is the gradient.'],
             ['Result', '4 steps per chunk; 9.4 FPS and 1.3 s to the first frame.']],
      extras=[['papers/dmd_overview.png', 'DMD Fig. 2'], ['videos/causvid_teacher.mp4', 'Teacher, 50 steps'], ['videos/causvid_student.mp4', 'CausVid, 4 steps'], ['videos/causvid_long.mp4', 'CausVid, 30 s']],
      takeaway='Distillation removes both the steps and the look-ahead.', refs=['causvid', 'causvidpage', 'dmd'])

slide('drift', 'Autoregressive rollouts drift', 2,
      'Сказать: Видео из проекта Diffusion Forcing: модель продолжает видео Minecraft кадр за кадром, далеко за пределы длины обучения. Нижняя строка — teacher forcing: модель училась предсказывать следующий кадр по настоящим прошлым кадрам, а на генерации видит свои, с ошибками. Ошибки накапливаются, и через несколько секунд видео превращается в шум. Средняя строка — обычная диффузия по всей последовательности, для сравнения. Верхняя — Diffusion Forcing с независимым шумом по кадрам, она держится дольше.\n\n'
      'Вопрос: Почему ошибка именно накапливается, а не остаётся постоянной?\n\n'
      'Ответ: Каждый следующий кадр строится по контексту, которого модель не видела на обучении; её ошибка добавляется к ошибке контекста, и контекст уходит от данных всё дальше.',
      'Ответ — Self Forcing: обучать на собственных прогонах. Сравним на одном промпте.',
      text='Video prediction far beyond the training length; rows: Diffusion Forcing, full-sequence diffusion, teacher forcing.',
      figure='videos/df_minecraft_drift.mp4', caption='Video: Chen et al. 2024, Diffusion Forcing project page (played at 0.5×)', layout='focus',
      takeaway='Training on clean context and sampling on own context causes drift.', refs=['df'])

slide('sf_compare', 'One prompt, three models', 3,
      'Сказать: Self Forcing отвечает на вопрос прошлого слайда: на обучении модель делает ровно то же, что на генерации, — авторегрессионный прогон с KV-кэшем на собственных кадрах, — а весь клип оценивается распределительной потерей (DMD). MSE к настоящему видео не подходит: правдоподобных продолжений много. Чтобы прогон помещался в память, градиент идёт только через последний шаг денойзинга каждого кадра. Основа — Wan 2.1 T2V 1.3B; 17 кадров в секунду и задержка меньше секунды на одной H100.\n\n'
      'Сказать: Один и тот же промпт про женщину на улице Токио, все ролики 832 × 480, 5 секунд, со страницы проекта Self Forcing. Слева — исходная двунаправленная Wan 2.1 1.3B: 50 шагов с CFG, весь клип сразу. В центре — CausVid: каузальный студент за 4 шага; авторы Self Forcing отмечают, что у него из-за накопления ошибок насыщенность растёт со временем. Справа — Self Forcing: та же каузальная схема, но обучена на собственных прогонах. Под слайдом — ещё две авторегрессионные модели на том же промпте: SkyReels-V2 и MAGI-1. Вывод: потоковое видео — это каузальное внимание плюс студент на 4 шага, обученный на собственных прогонах; число шагов задаёт дистилляция, а не решатель.\n\n'
      'Показать: Насыщенность цветов у CausVid к концу ролика и стабильность лица и фона справа.\n\n'
      'Если спросят: Это отобранные авторами примеры; количественное сравнение — в таблицах статьи Self Forcing (VBench и пользовательские предпочтения). У автоматических метрик видео (VBench, FVD) свои ограничения: они плохо ловят физику и долгую согласованность.',
      'Куда всё это движется?',
      text='Self Forcing trains on its own rollouts, as at test time. Prompt: a stylish woman walks down a Tokyo street.',
      figures=['videos/sf_wan.mp4', 'videos/sf_causvid.mp4', 'videos/sf_selfforcing.mp4'],
      figure_labels=['Wan 2.1 1.3B (teacher, bidirectional)', 'CausVid (causal, few steps)', 'Self Forcing (causal, few steps)'],
      layout='gallery',
      extras=[['videos/sf_skyreels.mp4', 'SkyReels-V2 1.3B, same prompt'], ['videos/sf_magi.mp4', 'MAGI-1 4.5B, same prompt']],
      takeaway='Streaming video = causal attention + a 4-step student trained on its own rollouts.', refs=['selfforcing', 'sfpage', 'causvid'])

slide('realtime_worlds', 'From clips to real-time worlds', 2,
      'Сказать: Куда это движется. Krea Realtime 14B — Wan 2.1 14B, дистиллированный методом Self Forcing: 11 кадров в секунду при 4 шагах на одной B200. Слева его маска внимания: блочно-каузальная, как кадрово-каузальная маска со слайда про внимание. Genie 3 от DeepMind — модель мира: по текстовому описанию строит среду, по которой можно перемещаться в реальном времени, 720p при 24 кадрах в секунду, и мир остаётся согласованным несколько минут. Архитектура Genie 3 не опубликована, но задача та же: авторегрессия по кадрам с учётом всей траектории. LTX-2 добавляет звук: одна DiT-модель генерирует синхронные аудио и видео.\n\n'
      'Сказать: Итог семинара. Видео-модель — это каузальный 3D VAE, трансформер по пространственно-временным токенам и сэмплер; цена — токены × вызовы. Архитектура сокращает токены, сетка и дистилляция — вызовы, а каузальность с KV-кэшем и обучение на собственных прогонах превращают генератор клипов в интерактивный симулятор.\n\n'
      'Показать: Кнопки под слайдом: ролик Genie 3 — агент красит стену, отворачивается, и при повороте назад краска на месте (память мира); коллаж миров Genie 3; демо LTX-2 со звуком (включите звук в плеере).',
      '',
      figures=['papers/krea_mask.png', 'papers/genie3_athens.jpg'],
      figure_labels=['Krea Realtime 14B blog, Fig. 3: block-causal attention mask', 'Genie 3 blog: one generated world at 0:00, 0:20 and 0:40'], layout='wide',
      steps=[['Scale up', 'Krea Realtime 14B: Wan 2.1 14B distilled with Self Forcing; 11 fps with 4 steps on one B200.'],
             ['Interact', 'Genie 3: 720p at 24 fps, controlled in real time, consistent for a few minutes.'],
             ['Add sound', 'LTX-2: one DiT-based model generates synchronised audio and video.']],
      extras=[['videos/genie3.mp4', 'Genie 3: memory'], ['papers/genie3_worlds.jpg', 'Genie 3 worlds'], ['videos/ltx2_demo.mp4', 'LTX-2 with sound']],
      takeaway='The same blocks — causal VAE, video transformer, few-step student — now run as an interactive simulator.',
      refs=['krea', 'genie3', 'ltx2'])

main_minutes = sum(s['minutes'] for s in SLIDES if not s.get('appendix'))
assert main_minutes <= 90, main_minutes
assert len(SLIDES) == 34, len(SLIDES)
assert len({s['key'] for s in SLIDES}) == len(SLIDES)
for s in SLIDES:
    for k in s['refs']:
        assert k in REFS, k
