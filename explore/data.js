window.EXPLORE_CHAPTERS = {
  "01": {
    "vi": "Prior, Likelihood & Posterior",
    "en": "Prior, Likelihood & Posterior"
  },
  "02": {
    "vi": "Phân phối liên hợp & Hierarchical",
    "en": "Conjugate & Hierarchical Models"
  },
  "03": {
    "vi": "MCMC & Variational Inference",
    "en": "MCMC & Variational Inference"
  }
};

window.EXPLORE_NODES = {
  "overview": {
    "id": "overview",
    "level": 1,
    "parent": null,
    "scene": "overview",
    "children": [
      "bayes-update",
      "conjugate-hier",
      "mcmc-vi"
    ],
    "rel": [],
    "chapters": [
      "01",
      "02",
      "03"
    ],
    "title": {
      "vi": "Bản đồ Thống kê Bayes",
      "en": "Bayesian Statistics Concept Map"
    },
    "lead": {
      "vi": "Hành trình từ định lý Bayes, họ phân phối liên hợp đến lấy mẫu MCMC và suy diễn biến phân.",
      "en": "From Bayes' theorem and conjugate priors to MCMC sampling and variational inference."
    },
    "what": {
      "vi": "Thống kê Bayes xem tham số $\\theta$ là biến ngẫu nhiên và cập nhật phân phối niềm tin toàn phần khi có dữ liệu.",
      "en": "Bayesian inference treats parameters $\\theta$ as random variables and updates full belief distributions."
    },
    "how": {
      "vi": "Quy tắc cập nhật cốt lõi: $$p(\\theta \\mid \\mathcal{D}) = \\frac{p(\\mathcal{D} \\mid \\theta)\\, p(\\theta)}{p(\\mathcal{D})} \\propto \\text{Likelihood} \\times \\text{Prior}$$",
      "en": "Core Bayes update: $$p(\\theta \\mid \\mathcal{D}) = \\frac{p(\\mathcal{D} \\mid \\theta)\\, p(\\theta)}{p(\\mathcal{D})} \\propto \\text{Likelihood} \\times \\text{Prior}$$"
    },
    "why": {
      "vi": "Định lượng tự nhiên độ bất định (uncertainty) cho quyết định khoa học và mô hình học sâu.",
      "en": "Naturally quantifies uncertainty for scientific decisions and probabilistic ML."
    },
    "specs": [
      [
        {
          "vi": "Liên hợp",
          "en": "Conjugate"
        },
        "Beta–Binomial, Gamma–Poisson, Normal–Normal"
      ],
      [
        {
          "vi": "Xấp xỉ",
          "en": "Approximation"
        },
        "MCMC (Metropolis/HMC), Variational (ELBO)"
      ]
    ],
    "fact": {
      "vi": "Bấm ↗ Interactive Labs để kéo thanh dữ liệu và xem phân phối hậu nghiệm co hẹp dần theo thời gian thực.",
      "en": "Open ↗ Interactive Labs to adjust sample data and watch the posterior sharpen in real time."
    }
  },
  "bayes-update": {
    "id": "bayes-update",
    "level": 2,
    "parent": "overview",
    "scene": "bayes-update",
    "children": [],
    "rel": [
      "conjugate-hier",
      "mcmc-vi"
    ],
    "chapters": [
      "01"
    ],
    "title": {
      "vi": "Prior → Likelihood → Posterior",
      "en": "Prior → Likelihood → Posterior"
    },
    "lead": {
      "vi": "Hậu nghiệm hôm nay trở thành tiên nghiệm ngày mai — cập nhật tuần tự hoàn toàn tự nhiên.",
      "en": "Today's posterior becomes tomorrow's prior — sequential updating is automatic."
    },
    "what": {
      "vi": "Kết hợp tri thức nền (prior) và thông tin từ mẫu (likelihood) để thu được phân phối đầy đủ $p(\\theta \\mid D)$.",
      "en": "Combines domain knowledge (prior) with sample evidence (likelihood) into full posterior $p(\\theta\\mid D)$."
    },
    "how": {
      "vi": "Tích phân chuẩn hóa (evidence): $$p(D) = \\int p(D \\mid \\theta) p(\\theta)\\, d\\theta$$",
      "en": "Marginal likelihood (evidence): $$p(D) = \\int p(D \\mid \\theta) p(\\theta)\\, d\\theta$$"
    },
    "why": {
      "vi": "Tránh overfitting khi dữ liệu ít và cung cấp xác suất trực tiếp cho giả thuyết.",
      "en": "Regularizes small-data regimes and yields direct probabilities over hypotheses."
    },
    "specs": [
      [
        {
          "vi": "Khoảng tin cậy",
          "en": "Credible Interval"
        },
        "$P(a \\le \\theta \\le b \\mid D) = 0.95$"
      ],
      [
        {
          "vi": "Ước lượng điểm",
          "en": "Point est"
        },
        "MAP (mode), Posterior Mean"
      ]
    ],
    "fact": {
      "vi": "MAP với Gaussian prior tương đương chính xác hồi quy Ridge (L2 regularization).",
      "en": "MAP with a Gaussian prior is mathematically identical to Ridge (L2) regression."
    }
  },
  "conjugate-hier": {
    "id": "conjugate-hier",
    "level": 2,
    "parent": "overview",
    "scene": "conjugate-hier",
    "children": [],
    "rel": [
      "bayes-update",
      "mcmc-vi"
    ],
    "chapters": [
      "02"
    ],
    "title": {
      "vi": "Phân phối liên hợp & GP",
      "en": "Conjugate Priors & GPs"
    },
    "lead": {
      "vi": "Họ liên hợp giúp hậu nghiệm cùng dạng họ với tiên nghiệm — cập nhật chỉ bằng phép cộng.",
      "en": "Conjugate families keep the posterior in the same family — updates reduce to simple addition."
    },
    "what": {
      "vi": "Từ Beta–Binomial cho tỷ lệ thành công đến Gaussian Process cho hồi quy phi tham số kèm dải bất định.",
      "en": "From Beta–Binomial conversion rates to Gaussian Processes for nonparametric regression."
    },
    "how": {
      "vi": "Cập nhật Beta–Binomial sau $k$ lần thành công trên $n$ phép thử: $$\\theta \\mid k,n \\sim \\mathrm{Beta}(\\alpha + k,\\, \\beta + n - k)$$",
      "en": "Beta–Binomial update after $k$ successes in $n$ trials: $$\\theta \\mid k,n \\sim \\mathrm{Beta}(\\alpha + k,\\, \\beta + n - k)$$"
    },
    "why": {
      "vi": "Giúp tính toán tức thì cho bài toán Thompson Sampling, A/B testing và tối ưu Bayes.",
      "en": "Enables instant updates for Thompson Sampling, A/B tests, and Bayesian optimization."
    },
    "specs": [
      [
        {
          "vi": "Tỷ lệ",
          "en": "Proportions"
        },
        "Beta–Binomial"
      ],
      [
        {
          "vi": "Đếm sự kiện",
          "en": "Counts"
        },
        "Gamma–Poisson"
      ]
    ],
    "fact": {
      "vi": "Quá trình Gaussian (GP) là nền tảng của tối ưu siêu tham số Bayesian Optimization.",
      "en": "Gaussian Processes power Bayesian Optimization for expensive black-box tuning."
    }
  },
  "mcmc-vi": {
    "id": "mcmc-vi",
    "level": 2,
    "parent": "overview",
    "scene": "mcmc-vi",
    "children": [],
    "rel": [
      "bayes-update",
      "conjugate-hier"
    ],
    "chapters": [
      "03"
    ],
    "title": {
      "vi": "MCMC & Variational Inference",
      "en": "MCMC & Variational Inference"
    },
    "lead": {
      "vi": "Khi mẫu số $p(D)$ không tính được giải tích, ta lấy mẫu MCMC hoặc xấp xỉ biến phân (VI).",
      "en": "When evidence $p(D)$ is intractable, use MCMC sampling or Variational Inference (VI)."
    },
    "what": {
      "vi": "MCMC (Metropolis–Hastings, HMC/NUTS) sinh chuỗi mẫu hội tụ về $p(\\theta|D)$; VI tối ưu hóa hàm $q(\\theta)$ gần nhất theo KL.",
      "en": "MCMC simulates a Markov chain targeting $p(\\theta|D)$; VI fits a tractable $q(\\theta)$ by minimizing KL."
    },
    "how": {
      "vi": "Cận dưới bằng chứng (ELBO) biến suy diễn thành bài toán tối ưu: $$\\mathrm{ELBO}(q) = \\mathbb{E}_q[\\log p(x,z)] - \\mathbb{E}_q[\\log q(z)]$$",
      "en": "Evidence Lower Bound turns inference into optimization: $$\\mathrm{ELBO}(q) = \\mathbb{E}_q[\\log p(x,z)] - \\mathbb{E}_q[\\log q(z)]$$"
    },
    "why": {
      "vi": "Cho phép mở rộng mô hình xác suất lên hàng triệu điểm dữ liệu (VAE, Bayesian NN).",
      "en": "Scales probabilistic models to millions of observations (VAEs, Bayesian NNs)."
    },
    "specs": [
      [
        {
          "vi": "MCMC chuẩn",
          "en": "MCMC"
        },
        "Chính xác tiệm cận, chẩn đoán $\\hat{R} \\approx 1$"
      ],
      [
        {
          "vi": "VI / ELBO",
          "en": "VI / ELBO"
        },
        "Nhanh bằng GPU, xấp xỉ họ $q$"
      ]
    ],
    "fact": {
      "vi": "NUTS (No-U-Turn Sampler) dùng đạo hàm của log-posterior nên vượt trội Metropolis bước ngẫu nhiên.",
      "en": "NUTS uses log-posterior gradients, dramatically outperforming random-walk Metropolis."
    }
  }
};
