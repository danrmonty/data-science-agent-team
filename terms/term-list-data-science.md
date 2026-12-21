The coverage checker reads this file. Each unique bullet has one home in `library/`. Three names are listed twice: variational autoencoders, GANs, and diffusion models. Each of those names still has one home.

**Master Term List: Data Science and Machine Learning**

### Foundations & Mathematics

**Statistics & Probability**
- Probability distributions (Normal, Bernoulli, Poisson, Exponential, Beta, Multinomial)
- Expectation, variance, covariance, correlation
- Conditional probability and Bayes’ theorem
- Maximum likelihood estimation (MLE)
- Maximum a posteriori (MAP)
- Central limit theorem
- Law of large numbers
- Hypothesis testing
- p-value
- Confidence intervals
- Statistical significance
- Type I / Type II error
- Power of a test
- Multiple testing correction (Bonferroni, FDR)
- Bias-variance tradeoff
- Overfitting vs underfitting

**Linear Algebra & Calculus**
- Vectors, matrices, tensors
- Matrix multiplication
- Eigenvalues and eigenvectors
- Singular value decomposition (SVD)
- Gradient and partial derivatives
- Chain rule
- Jacobian and Hessian
- Convex optimization

### Supervised Learning

**Core Algorithms**
- Linear regression
- Logistic regression
- Polynomial regression
- Regularization (L1 / Lasso, L2 / Ridge, Elastic Net)
- Support vector machines (SVM)
- Kernel methods
- k-nearest neighbors (k-NN)
- Decision trees
- Random forests
- Gradient boosting (XGBoost, LightGBM, CatBoost)
- Naive Bayes

**Classification vs Regression**
- Binary classification
- Multi-class classification
- Multi-label classification
- Ordinal regression
- Quantile regression

### Unsupervised Learning

**Clustering**
- k-means
- Hierarchical clustering
- DBSCAN
- Gaussian mixture models (GMM)
- Cluster validity indices (silhouette, Davies-Bouldin)

**Dimensionality Reduction**
- Principal component analysis (PCA)
- t-SNE
- UMAP
- Autoencoders (for dimensionality reduction)
- Factor analysis

**Other Unsupervised Methods**
- Association rule learning
- Anomaly detection
- Isolation forest
- One-class SVM
- Density estimation

### Model Evaluation & Validation

**Validation Strategies**
- Train / validation / test split
- Cross-validation (k-fold, stratified, time-series)
- Nested cross-validation
- Leave-one-out cross-validation
- Holdout set
- Data leakage (target, temporal, entity)
- Baseline

**Metrics — Classification**
- Accuracy
- Precision
- Recall / sensitivity
- Specificity
- F1 score
- ROC curve
- AUC-ROC
- Precision-recall curve
- AUC-PR
- Confusion matrix
- Log loss / cross-entropy
- Brier score

**Metrics — Regression**
- Mean squared error (MSE)
- Root mean squared error (RMSE)
- Mean absolute error (MAE)
- R-squared
- Adjusted R-squared
- Mean absolute percentage error (MAPE)

**Other Evaluation Concepts**
- Calibration
- Threshold tuning
- Cost-sensitive learning
- Learning curves
- Validation curves

### Feature Engineering & Preprocessing

- Feature scaling (standardization, min-max, robust)
- Encoding categorical variables (one-hot, ordinal, target, embedding)
- Handling missing values
- Imputation strategies
- Feature selection
- Feature extraction
- Polynomial features
- Interaction features
- Binning / discretization
- Outlier treatment
- Text vectorization (TF-IDF, bag-of-words)
- Time-based features
- Lag features
- Rolling statistics

### Ensemble Methods

- Bagging
- Boosting
- Stacking
- Blending
- Voting classifiers / regressors
- Out-of-bag error

### Deep Learning & Neural Networks

**Core Concepts**
- Perceptron
- Multilayer perceptron (MLP)
- Activation functions (ReLU, sigmoid, tanh, GELU, Swish)
- Backpropagation
- Loss functions
- Optimizers (SGD, Momentum, Adam, AdamW, RMSProp)
- Learning rate scheduling
- Batch normalization
- Layer normalization
- Dropout
- Weight initialization
- Vanishing / exploding gradients

**Architectures**
- Convolutional neural networks (CNNs)
- Recurrent neural networks (RNNs)
- Long short-term memory (LSTM)
- Gated recurrent units (GRU)
- Transformers
- Attention mechanisms
- Self-attention
- Multi-head attention
- Residual connections / ResNets
- Autoencoders
- Variational autoencoders (VAEs)
- Generative adversarial networks (GANs)
- Diffusion models

**Training Practices**
- Mini-batch training
- Epochs
- Early stopping
- Gradient clipping
- Mixed precision training
- Transfer learning
- Fine-tuning
- Domain adaptation

### Natural Language Processing (NLP)

- Tokenization
- Subword tokenization (BPE, WordPiece, SentencePiece)
- Embeddings (Word2Vec, GloVe, fastText)
- Contextual embeddings
- Language models
- Sequence-to-sequence models
- Named entity recognition (NER)
- Part-of-speech tagging
- Sentiment analysis
- Text classification
- Machine translation
- Question answering
- Summarization
- Retrieval-augmented generation (RAG)

### Computer Vision

- Image classification
- Object detection
- Semantic segmentation
- Instance segmentation
- Image generation
- Data augmentation (for images)
- Convolutional filters
- Pooling layers
- Vision transformers (ViT)

### Reinforcement Learning

- Agent, environment, state, action, reward
- Markov decision process (MDP)
- Policy
- Value function
- Q-learning
- Deep Q-networks (DQN)
- Policy gradient methods
- Actor-critic methods
- Exploration vs exploitation
- Reward shaping
- Multi-agent reinforcement learning

### Generative Models

- Generative adversarial networks (GANs)
- Variational autoencoders (VAEs)
- Diffusion models
- Flow-based models
- Large language models (LLMs)
- Autoregressive models
- Prompt engineering
- In-context learning
- Few-shot learning
- Zero-shot learning

### Model Interpretability & Explainability

- Feature importance
- Partial dependence plots
- SHAP (SHapley Additive exPlanations)
- LIME
- Attention visualization
- Saliency maps
- Counterfactual explanations
- Model distillation

### Fairness, Bias & Ethics

- Algorithmic bias
- Disparate impact
- Fairness metrics (demographic parity, equalized odds, equal opportunity)
- Bias mitigation techniques
- Data privacy
- Differential privacy
- Model cards
- Datasheets for datasets

### Production & MLOps (High-Level)

- Training-serving skew
- Data drift
- Concept drift
- Model monitoring
- Online learning
- Batch inference
- Real-time inference
- Model registry
- Experiment tracking
- Feature store
- A/B testing for models
- Canary deployments
- Shadow mode

### Advanced & Specialized Topics

- Causal inference
- Causal graphs
- Treatment effects
- Instrumental variables
- Survival analysis
- Time series forecasting (ARIMA, Prophet, N-BEATS, Temporal Fusion Transformers)
- Graph neural networks (GNNs)
- Multi-task learning
- Meta-learning
- Self-supervised learning
- Contrastive learning
- Active learning
- Semi-supervised learning
- Weak supervision
- Bayesian methods
- Gaussian processes
- Probabilistic programming

This list is structured for reference, prompting, and systematic learning. It prioritizes concepts that appear repeatedly in practice, interviews, and production systems.