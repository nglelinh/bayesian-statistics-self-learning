window.EXPLORE_SCENES = {};
(function () {
  const K = window.ExploreKit;

  window.EXPLORE_SCENES["overview"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Bayesian Statistics \u2014 Updating Beliefs with Data" : "Th\u1ed1ng k\u00ea Bayes \u2014 C\u1eadp nh\u1eadt Ni\u1ec1m tin b\u1eb1ng D\u1eef li\u1ec7u", L === "en" ? "Click each pillar (\u2197) to inspect formulas and inference algorithms" : "B\u1ea5m t\u1eebng tr\u1ee5 c\u1ed9t (\u2197) \u0111\u1ec3 xem c\u00f4ng th\u1ee9c v\u00e0 thu\u1eadt to\u00e1n suy di\u1ec5n");
    const c1 = K.card(svg, 42, 102, 274, 466, {
      accent: "#10b981",
      badge: L === "en" ? "PILLAR 1 \u00b7 CORE" : "TR\u1ee4 C\u1ed8T 1 \u00b7 C\u1ed0T L\u00d5I",
      title: L === "en" ? "Prior \u2192 Likelihood \u2192 Posterior" : "Prior \u2192 Likelihood \u2192 Posterior",
      sub: "MAP \u00b7 Credible Interval",
      formula: "p(\u03b8|D) \u221d p(D|\u03b8) p(\u03b8)",
      targetId: "bayes-update", go: go
    });
    K.block(svg, "bayes-update", 66, 212, 104, 92, { label: "Bayes Rule", targetId: "bayes-update", go: go });
    K.block(svg, "bell-curve", 188, 212, 104, 92, { label: "Prior/Post", targetId: "bayes-update", go: go });
    K.block(svg, "entropy-kl", 94, 344, 170, 108, { label: "KL / Update", targetId: "bayes-update", go: go });
    K.mathPill(svg, 179, 498, 224, "Evidence normalizes \u222b = 1", { accent: "#10b981" });
    const c2 = K.card(svg, 343, 102, 274, 466, {
      accent: "#2563eb",
      badge: L === "en" ? "PILLAR 2 \u00b7 CONJUGATE" : "TR\u1ee4 C\u1ed8T 2 \u00b7 GI\u1ea2I T\u00cdCH",
      title: L === "en" ? "Conjugate Priors & GPs" : "Ph\u00e2n ph\u1ed1i li\u00ean h\u1ee3p & GP",
      sub: "Beta-Binomial \u00b7 Gaussian Proc",
      formula: "Beta(\u03b1+k, \u03b2+n-k)",
      targetId: "conjugate-hier", go: go
    });
    K.block(svg, "gaussian-process", 367, 212, 104, 92, { label: "GP Prior", targetId: "conjugate-hier", go: go });
    K.block(svg, "bayes-update", 489, 212, 104, 92, { label: "Conjugate", targetId: "conjugate-hier", go: go });
    K.block(svg, "regression-fit", 395, 344, 170, 108, { label: "Bayes Reg", targetId: "conjugate-hier", go: go });
    K.mathPill(svg, 480, 498, 224, "Closed-form update", { accent: "#2563eb" });
    const c3 = K.card(svg, 644, 102, 274, 466, {
      accent: "#7c3aed",
      badge: L === "en" ? "PILLAR 3 \u00b7 APPROX" : "TR\u1ee4 C\u1ed8T 3 \u00b7 X\u1ea4P X\u1ec8",
      title: L === "en" ? "MCMC & Variational Inference" : "MCMC & Variational Inference",
      sub: "Metropolis \u00b7 HMC \u00b7 ELBO",
      formula: "\u03b1 = min(1, p(\u03b8*)/p(\u03b8))",
      targetId: "mcmc-vi", go: go
    });
    K.block(svg, "markov-chain", 668, 212, 104, 92, { label: "MCMC Chain", targetId: "mcmc-vi", go: go });
    K.block(svg, "monte-carlo", 790, 212, 104, 92, { label: "Samples", targetId: "mcmc-vi", go: go });
    K.block(svg, "optimization-valley", 696, 344, 170, 108, { label: "ELBO Opt", targetId: "mcmc-vi", go: go });
    K.mathPill(svg, 781, 498, 224, "max ELBO = min KL(q\u2016p)", { accent: "#7c3aed" });
    K.connector(svg, [[316, 330], [343, 330]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[617, 330], [644, 330]], { arrow: true, flow: true, color: "#2563eb" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Quy tắc Bayes",
                  "en": "Bayes Update"
            },
            "desc": {
                  "vi": "Nhân tiên nghiệm (Prior) với hợp lý (Likelihood) để nhận hậu nghiệm.",
                  "en": "Multiplies Prior by Likelihood to produce the Posterior."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Mô hình liên hợp",
                  "en": "Conjugate Models"
            },
            "desc": {
                  "vi": "Cập nhật siêu tham số giải tích đóng không cần tích phân số.",
                  "en": "Closed-form hyperparameter updates without numerical integration."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "MCMC & VI",
                  "en": "MCMC & VI"
            },
            "desc": {
                  "vi": "Xấp xỉ hậu nghiệm phức tạp bằng chuỗi Markov hoặc tối ưu ELBO.",
                  "en": "Approximates intractable posteriors via Markov chains or ELBO."
            }
      }
];
    const groups = [c1, c2, c3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["bayes-update"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Prior \u2192 Likelihood \u2192 Posterior" : "Prior \u2192 Likelihood \u2192 Posterior", L === "en" ? "Belief updating pipeline and Bayesian credible intervals" : "Chu tr\u00ecnh c\u1eadp nh\u1eadt ni\u1ec1m tin v\u00e0 kho\u1ea3ng tin c\u1eady Bayes");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Prior p(\u03b8)" : "Ti\u00ean nghi\u1ec7m",
      sub: "Ni\u1ec1m tin ban \u0111\u1ea7u",
      formula: "\u03b8 ~ p(\u03b8)"
    });
    K.block(svg, "bell-curve", 102, 256, 140, 118, { label: "Prior" });
    K.mathPill(svg, 172, 428, 208, "Domain knowledge", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Likelihood" : "H\u1ee3p l\u00fd",
      sub: "B\u1eb1ng ch\u1ee9ng d\u1eef li\u1ec7u",
      formula: "p(D | \u03b8)"
    });
    K.block(svg, "bayes-update", 410, 256, 140, 118, { label: "Bayes" });
    K.mathPill(svg, 480, 428, 208, "Observed data", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Posterior" : "H\u1eadu nghi\u1ec7m",
      sub: "Ph\u00e2n ph\u1ed1i sau c\u1eadp nh\u1eadt",
      formula: "p(\u03b8 | D)"
    });
    K.block(svg, "entropy-kl", 718, 256, 140, 118, { label: "Posterior" });
    K.mathPill(svg, 788, 428, 208, "Full uncertainty", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "Posterior predictive: \u222b p(x*|\u03b8) p(\u03b8|D) d\u03b8", { accent: "#10b981" });
    const steps = [
      {
            "ch": "01",
            "title": {
                  "vi": "Prior",
                  "en": "Prior"
            },
            "desc": {
                  "vi": "Mã hóa hiểu biết ban đầu về tham số $\\theta$ dưới dạng phân phối.",
                  "en": "Encodes initial beliefs over $\\theta$ as a probability distribution."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Likelihood",
                  "en": "Likelihood"
            },
            "desc": {
                  "vi": "Chấm điểm mức độ phù hợp của từng $\\theta$ với dữ liệu quan sát.",
                  "en": "Scores how plausibly each $\\theta$ generated the observed data."
            }
      },
      {
            "ch": "01",
            "title": {
                  "vi": "Posterior",
                  "en": "Posterior"
            },
            "desc": {
                  "vi": "Dung hòa tiên nghiệm và dữ liệu; mẫu càng lớn dữ liệu càng lấn át.",
                  "en": "Blends prior and data; as $n$ grows, data dominates the prior."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["conjugate-hier"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "Conjugate Priors & GPs" : "Ph\u00e2n ph\u1ed1i li\u00ean h\u1ee3p & GP", L === "en" ? "Closed-form hyperparameter updates and Gaussian Processes" : "C\u1eadp nh\u1eadt si\u00eau tham s\u1ed1 gi\u1ea3i t\u00edch v\u00e0 qu\u00e1 tr\u00ecnh Gaussian");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Beta\u2013Binomial" : "Beta\u2013Binomial",
      sub: "C\u1eadp nh\u1eadt \u0111\u1ebfm",
      formula: "\u03b1'=\u03b1+k, \u03b2'=\u03b2+n-k"
    });
    K.block(svg, "bayes-update", 102, 256, 140, 118, { label: "Conjugate" });
    K.mathPill(svg, 172, 428, 208, "Analytical form", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Bayes Linear" : "Bayes Regression",
      sub: "Ph\u00e2n ph\u1ed1i tr\u1ecdng s\u1ed1",
      formula: "w ~ N(\u03bc\u2099, \u03a3\u2099)"
    });
    K.block(svg, "regression-fit", 410, 256, 140, 118, { label: "Weights" });
    K.mathPill(svg, 480, 428, 208, "Predictive bands", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "Gaussian Process" : "Gaussian Process",
      sub: "Nh\u00e2n RBF / Mat\u00e9rn",
      formula: "K_ij = k(x\u1d62, x\u2c7c)"
    });
    K.block(svg, "gaussian-process", 718, 256, 140, 118, { label: "GP Kernel" });
    K.mathPill(svg, 788, 428, 208, "Smooth uncertainty", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "GP: f(x) ~ GP(m(x), k(x, x'))", { accent: "#2563eb" });
    const steps = [
      {
            "ch": "02",
            "title": {
                  "vi": "Liên hợp",
                  "en": "Conjugacy"
            },
            "desc": {
                  "vi": "Cập nhật tham số hậu nghiệm tức thì không cần lấy mẫu số.",
                  "en": "Updates posterior parameters in closed form."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Hồi quy Bayes",
                  "en": "Bayesian Reg"
            },
            "desc": {
                  "vi": "Đường hồi quy kèm dải bất định rộng hơn ở vùng thiếu dữ liệu.",
                  "en": "Produces regression bands that widen where data is sparse."
            }
      },
      {
            "ch": "02",
            "title": {
                  "vi": "Gaussian Process",
                  "en": "GP"
            },
            "desc": {
                  "vi": "Định nghĩa phân phối trực tiếp trên không gian hàm qua ma trận nhân $K$.",
                  "en": "Places a prior directly over functions via kernel matrix $K$."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.EXPLORE_SCENES["mcmc-vi"] = function (ctx) {
    const svg = ctx.svg, L = ctx.lang, go = ctx.go;
    K.initStage(svg);
    K.header(svg, L === "en" ? "MCMC & Variational Inference" : "MCMC & Variational Inference", L === "en" ? "Two pillars for high-dimensional posteriors: sampling vs optimization" : "Hai tr\u1ee5 c\u1ed9t t\u00ednh to\u00e1n h\u1eadu nghi\u1ec7m nhi\u1ec1u chi\u1ec1u: l\u1ea5y m\u1eabu v\u00e0 t\u1ed1i \u01b0u");
    const s1 = K.card(svg, 48, 134, 248, 360, {
      accent: "#10b981",
      badge: "STEP 01",
      title: L === "en" ? "Markov Chain" : "Chu\u1ed7i Markov",
      sub: "Detailed balance",
      formula: "\u03c0(x)T(x\u2192y)=\u03c0(y)T(y\u2192x)"
    });
    K.block(svg, "markov-chain", 102, 256, 140, 118, { label: "MCMC" });
    K.mathPill(svg, 172, 428, 208, "Stationary \u03c0", { accent: "#10b981" });
    const s2 = K.card(svg, 356, 134, 248, 360, {
      accent: "#2563eb",
      badge: "STEP 02",
      title: L === "en" ? "Sampling" : "Ch\u1ea9n \u0111o\u00e1n m\u1eabu",
      sub: "Burn-in & R-hat",
      formula: "R\u0302 < 1.01"
    });
    K.block(svg, "monte-carlo", 410, 256, 140, 118, { label: "Trace / ESS" });
    K.mathPill(svg, 480, 428, 208, "Effective samples", { accent: "#2563eb" });
    const s3 = K.card(svg, 664, 134, 248, 360, {
      accent: "#7c3aed",
      badge: "STEP 03",
      title: L === "en" ? "ELBO / VI" : "T\u1ed1i \u01b0u ELBO",
      sub: "Min KL(q \u2016 p)",
      formula: "log p(x) \u2265 ELBO"
    });
    K.block(svg, "optimization-valley", 718, 256, 140, 118, { label: "Variational" });
    K.mathPill(svg, 788, 428, 208, "Scales to big data", { accent: "#7c3aed" });
    K.connector(svg, [[296, 314], [356, 314]], { arrow: true, flow: true, color: "#10b981" });
    K.connector(svg, [[604, 314], [664, 314]], { arrow: true, flow: true, color: "#2563eb" });
    K.mathPill(svg, 480, 540, 560, "PyMC / Stan / NumPyro run NUTS (HMC)", { accent: "#7c3aed" });
    const steps = [
      {
            "ch": "03",
            "title": {
                  "vi": "Đề xuất & Chấp nhận",
                  "en": "Propose & Accept"
            },
            "desc": {
                  "vi": "Metropolis giữ mẫu mới khi mật độ cao hơn hoặc theo xác suất $\\alpha$.",
                  "en": "Metropolis accepts higher-density proposals or randomly with probability $\\alpha$."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Hội tụ",
                  "en": "Convergence"
            },
            "desc": {
                  "vi": "Kiểm tra số mẫu hữu hiệu (ESS) và thống kê $\\hat{R}$ trên nhiều chuỗi song song.",
                  "en": "Monitors ESS and $\\hat{R}$ across multiple parallel chains."
            }
      },
      {
            "ch": "03",
            "title": {
                  "vi": "Biến phân",
                  "en": "Variational"
            },
            "desc": {
                  "vi": "Cực đại hóa ELBO giúp huấn luyện suy diễn bằng SGD tốc độ cao.",
                  "en": "Maximizes ELBO so inference trains with fast SGD."
            }
      }
];
    const groups = [s1, s2, s3];
    return K.stepController(ctx, steps, function (i) { K.highlightGroup(groups, i); });
  };

  window.CourseExplorer.init({
    storageKey: "bayes-explore-lang",
    brand: { vi: "Kh\u00e1m ph\u00e1 Th\u1ed1ng k\u00ea Bayes", en: "Bayesian Stats Explorer" },
    docTitle: { vi: "Kh\u00e1m ph\u00e1 Th\u1ed1ng k\u00ea Bayes \u2014 Interactive Explorer", en: "Bayesian Statistics Explorer \u2014 Interactive Concept Map" },
    rootId: "overview"
  });
})();
