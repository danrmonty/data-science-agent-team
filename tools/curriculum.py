"""Industry sentences for recognized terms. In-force notes own the operating bullets."""

# facet, then "term || sentence" lines. A term with no "||" is a facet name.

CURRICULUM = """
foundations
Probability distributions (Normal, Bernoulli, Poisson, Exponential, Beta, Multinomial) || A distribution assigns probability to the values a random variable can take. The named families are common models for continuous, binary, count, waiting-time, proportion, and multi-category outcomes.
Expectation, variance, covariance, correlation || Expectation is the probability-weighted average. Variance is spread around it. Covariance and correlation measure linear association between two variables.
Conditional probability and Bayes’ theorem || Conditional probability is the probability of one event given another. Bayes’ theorem reverses a conditional probability using the prior and the likelihood.
Maximum likelihood estimation (MLE) || Maximum likelihood estimation picks the parameter value that makes the observed sample most probable under the stated model.
Maximum a posteriori (MAP) || Maximum a posteriori estimation picks the parameter value that is most probable given the sample and a prior.
Central limit theorem || The central limit theorem says that the average of many independent draws approaches a normal distribution as the sample grows, under standard conditions.
Law of large numbers || The law of large numbers says the sample average converges to the expected value as the number of independent draws grows.
Hypothesis testing || A hypothesis test compares the sample with a stated null hypothesis using a rule chosen before seeing the result.
p-value || A p-value is the probability, if the null hypothesis is true, of a result at least as extreme as the one observed.
Confidence intervals || A confidence interval is a range from a procedure that covers the true parameter at a stated rate across repeated samples.
Statistical significance || Statistical significance means a prechosen test threshold was crossed. It is not the size of the effect and it is not a decision to promote a model.
Type I / Type II error || A Type I error rejects a true null hypothesis. A Type II error fails to reject a false null hypothesis.
Multiple testing correction (Bonferroni, FDR) || A multiple-testing correction limits false positives when many tests share one decision. Bonferroni bounds any false positive. False-discovery rate bounds the expected share of false discoveries among rejections.
Bias-variance tradeoff || Bias is error from a model that is too simple. Variance is error from a model that moves too much with the sample. Reducing one often increases the other.
Overfitting vs underfitting || Overfitting matches noise in the training sample. Underfitting misses structure that the data support.
Vectors, matrices, tensors || Vectors, matrices, and tensors are arrays of numbers with one, two, or more axes. Models use them for features, weights, and batches.
Matrix multiplication || Matrix multiplication composes linear maps. It is the computation inside a linear layer.
Eigenvalues and eigenvectors || An eigenvector keeps its direction under a linear map. The eigenvalue is how much that direction is scaled.
Singular value decomposition (SVD) || Singular value decomposition factors a matrix into orthogonal directions and nonnegative scales.
Gradient and partial derivatives || A partial derivative is the slope along one input. The gradient is the vector of those slopes and points toward the steepest increase.
Chain rule || The chain rule differentiates a composition of functions. Backpropagation is that rule on a network.
Jacobian and Hessian || The Jacobian is the matrix of first partial derivatives. The Hessian is the matrix of second partial derivatives.
Convex optimization || A convex problem has a convex objective and a convex feasible set, so a local minimum is a global minimum.

supervised
Linear regression || Linear regression predicts a number as a weighted sum of features plus an intercept.
Logistic regression || Logistic regression models the log-odds of a class as a linear score and maps that score to a probability.
Polynomial regression || Polynomial regression adds powers of the inputs so a linear fit can follow a curve.
Regularization (L1 / Lasso, L2 / Ridge, Elastic Net) || Regularization adds a penalty on the weights. L1 can set weights to zero. L2 shrinks them. Elastic Net mixes the two penalties.
Support vector machines (SVM) || A support vector machine finds a class boundary that maximizes the margin, with a penalty for points on the wrong side.
Kernel methods || A kernel computes similarity in a higher-dimensional feature space without writing that space out.
k-nearest neighbors (k-NN) || k-nearest neighbors predicts from the k closest training points under a chosen distance.
Decision trees || A decision tree reaches a prediction by a sequence of feature thresholds, with one prediction in each leaf.
Random forests || A random forest averages many trees. Each tree sees a bootstrap sample and a random subset of features.
Gradient boosting (XGBoost, LightGBM, CatBoost) || Gradient boosting adds models that correct the current ensemble’s residual. The named libraries are implementations of that idea.
Naive Bayes || Naive Bayes applies Bayes’ theorem under an assumption that features are independent given the class.
Binary classification || Binary classification assigns one of two labels.
Multi-class classification || Multi-class classification assigns one label from three or more labels that exclude each other.
Multi-label classification || Multi-label classification may assign more than one label to the same example.
Ordinal regression || Ordinal regression predicts a label on an ordered scale without treating the gaps between labels as equal numbers.
Quantile regression || Quantile regression estimates a chosen quantile of the outcome rather than only the mean.

unsupervised
k-means || k-means partitions points into k groups by minimizing squared distance to the group centers.
Hierarchical clustering || Hierarchical clustering builds a tree of merges or splits. A cut of that tree is a clustering.
DBSCAN || DBSCAN forms clusters from dense neighborhoods and marks points in sparse regions as noise.
Gaussian mixture models (GMM) || A Gaussian mixture models the data as a weighted set of Gaussian components and assigns soft membership.
Cluster validity indices (silhouette, Davies-Bouldin) || A cluster validity index scores a clustering. The score does not prove that the groups are the true classes.
Principal component analysis (PCA) || Principal component analysis finds orthogonal directions of greatest variance and can drop the smaller ones.
t-SNE || t-SNE places high-dimensional points in a low dimension while trying to keep local neighborhoods together.
UMAP || UMAP places high-dimensional points in a low dimension while trying to keep more of the broader structure than a purely local map.
Autoencoders (for dimensionality reduction) || An autoencoder used for reduction compresses each input through a bottleneck and reconstructs it. The bottleneck is the reduced representation.
Factor analysis || Factor analysis models observed variables as noisy linear combinations of a smaller set of latent factors.
Association rule learning || Association rule learning finds co-occurring items and reports support and confidence for a rule.
Anomaly detection || Anomaly detection flags observations that are rare under a model of ordinary data.
Isolation forest || An isolation forest isolates points with random splits. Points that isolate in few splits score as anomalies.
One-class SVM || A one-class SVM learns a boundary around ordinary examples and flags points outside that boundary.
Density estimation || Density estimation estimates how probability is spread over the input space. It does not by itself assign a class.

evaluation
Cross-validation (k-fold, stratified, time-series) || Cross-validation rotates which slice of the data is held out. Stratified folds keep class rates. Time-series folds do not train on later times.
Nested cross-validation || Nested cross-validation uses an inner loop to choose settings and an outer loop to estimate the performance of that choice.
Leave-one-out cross-validation || Leave-one-out cross-validation trains on every point but one, and repeats once per point.
Accuracy || Accuracy is the share of predictions whose label matches the recorded label.
Precision || Precision is the share of positive predictions that are truly positive.
Recall / sensitivity || Recall is the share of true positive labels that the model found.
Specificity || Specificity is the share of true negative labels that the model correctly rejected.
F1 score || The F1 score is the harmonic mean of precision and recall.
ROC curve || A receiver-operating-characteristic curve plots the true-positive rate against the false-positive rate as the decision threshold moves.
AUC-ROC || AUC-ROC is the area under the ROC curve. It summarizes ranking quality across thresholds.
Precision-recall curve || A precision-recall curve plots precision against recall as the decision threshold moves.
AUC-PR || AUC-PR is the area under the precision-recall curve. It is the more informative summary when positive labels are rare.
Confusion matrix || A confusion matrix counts each pair of predicted class and recorded class.
Log loss / cross-entropy || Log loss penalizes confident wrong probabilities. Cross-entropy is that penalty for a probabilistic classifier.
Brier score || The Brier score is the mean squared gap between a predicted probability and the recorded outcome.
Mean squared error (MSE) || Mean squared error is the mean of squared gaps between prediction and outcome.
Root mean squared error (RMSE) || Root mean squared error is the square root of mean squared error, in the units of the outcome.
Mean absolute error (MAE) || Mean absolute error is the mean of absolute gaps between prediction and outcome.
R-squared || R-squared is the share of outcome variance explained relative to predicting the mean.
Adjusted R-squared || Adjusted R-squared reduces R-squared when added features do not earn their extra flexibility.
Mean absolute percentage error (MAPE) || Mean absolute percentage error expresses absolute error as a percentage of the recorded value. It is undefined when that value is zero.
Threshold tuning || Threshold tuning chooses a cutoff on an existing score for a stated cost or rate. It does not change trained weights.
Cost-sensitive learning || Cost-sensitive learning trains or decides under unequal costs for different mistakes.
Learning curves || A learning curve plots a score against training-set size or against training progress.
Validation curves || A validation curve plots a score against one model setting.

features
Feature scaling (standardization, min-max, robust) || Feature scaling puts numeric inputs on a comparable range. Standardization uses mean and spread. Min-max uses the observed range. Robust scaling uses the median and quartiles.
Encoding categorical variables (one-hot, ordinal, target, embedding) || Encoding turns categories into numbers. One-hot uses indicators. Ordinal encoding uses an order. Target encoding uses the outcome. An embedding learns a vector.
Handling missing values || A missing-value rule says what the pipeline does when an input is absent. Dropping the row, imputing, and an explicit missing flag are different rules.
Imputation strategies || Imputation fills a missing input. Typical fills are a constant, a median, or a prediction from the other inputs.
Feature selection || Feature selection keeps a subset of inputs and drops the rest.
Feature extraction || Feature extraction builds new inputs from raw inputs, such as components, counts, or embeddings.
Polynomial features || Polynomial features add powers and products of inputs so a linear model can fit curvature.
Interaction features || An interaction feature combines two or more inputs so their joint effect can be represented.
Binning / discretization || Binning maps a numeric input onto ordered intervals.
Outlier treatment || Outlier treatment is the rule for extreme values: keep them, cap them, remove them, or model them. The rule is not permission to delete inconvenient labels.
Text vectorization (TF-IDF, bag-of-words) || Bag-of-words counts tokens. TF-IDF down-weights tokens that appear in many documents.
Time-based features || A time-based feature encodes calendar position, age, or time since an event.
Lag features || A lag feature is an earlier value of a series, shifted by a fixed number of steps.
Rolling statistics || A rolling statistic aggregates a trailing window, for example by mean or sum.

ensembles
Bagging || Bagging trains models on bootstrap samples and averages them to reduce variance.
Boosting || Boosting trains models in sequence so each one emphasizes the current residual or the current weighted errors.
Stacking || Stacking trains a model whose inputs are the outputs of other models.
Blending || Blending mixes model outputs with weights chosen on a held-out set, often as a simple average.
Voting classifiers / regressors || A voting ensemble aggregates class votes or averages numeric predictions from several models.
Out-of-bag error || Out-of-bag error scores each tree on the training rows that its bootstrap sample left out.

deep-learning
Perceptron || A perceptron is one linear threshold unit.
Multilayer perceptron (MLP) || A multilayer perceptron stacks dense layers and nonlinear activations.
Activation functions (ReLU, sigmoid, tanh, GELU, Swish) || An activation function is a nonlinearity applied to a layer output. The named functions are common choices.
Backpropagation || Backpropagation computes the gradient of the loss with respect to each weight by the chain rule.
Loss functions || A loss function scores one prediction against its target. Training minimizes the average loss.
Optimizers (SGD, Momentum, Adam, AdamW, RMSProp) || An optimizer updates weights from gradients. The named methods differ in how they scale the step and how they remember earlier gradients.
Learning rate scheduling || A learning-rate schedule changes the step size over the course of training.
Batch normalization || Batch normalization rescales a layer using mean and variance from the current mini-batch.
Layer normalization || Layer normalization rescales a layer using statistics from that example, not from the batch.
Dropout || Dropout randomly zeros activations during training so units rely less on one another.
Weight initialization || Weight initialization sets the starting weights so early signals neither vanish nor explode.
Vanishing / exploding gradients || Vanishing gradients shrink toward zero as they pass through many layers. Exploding gradients grow without a useful bound.
Convolutional neural networks (CNNs) || A convolutional network applies shared local filters, which suits grids such as images.
Recurrent neural networks (RNNs) || A recurrent network updates a hidden state as it reads a sequence one step at a time.
Long short-term memory (LSTM) || Long short-term memory is a recurrent cell with gates that can carry a state across many steps.
Gated recurrent units (GRU) || A gated recurrent unit is a recurrent cell with a simpler gate structure than long short-term memory.
Transformers || A transformer mixes tokens in a sequence with attention blocks instead of recurrence.
Attention mechanisms || Attention forms an output as a weighted sum of values. The weights come from a similarity between queries and keys.
Self-attention || Self-attention uses the same sequence as queries, keys, and values.
Multi-head attention || Multi-head attention runs several attention maps in parallel and combines them.
Residual connections / ResNets || A residual connection adds a block’s input to its output so the block can learn a change. A residual network stacks those blocks.
Autoencoders || An autoencoder reconstructs its input from a learned code.
Variational autoencoders (VAEs) || A variational autoencoder encodes an input as a distribution and trains so that a sample from that distribution reconstructs the input.
Generative adversarial networks (GANs) || A generative adversarial network trains a generator and a discriminator against each other.
Diffusion models || A diffusion model learns to reverse a process that gradually added noise to the data.
Mini-batch training || Mini-batch training updates the weights on a subset of examples at each step.
Epochs || An epoch is one pass through the training set.
Early stopping || Early stopping ends training when a held-out score stops improving.
Gradient clipping || Gradient clipping limits the size of the gradient before the optimizer step.
Mixed precision training || Mixed-precision training stores some tensors in lower-precision floats to train faster, with a rule that keeps the numerical range safe.
Transfer learning || Transfer learning starts from a model already trained on a related task.
Fine-tuning || Fine-tuning continues training a pretrained model on the target examples.
Domain adaptation || Domain adaptation changes a model so it still works when the target inputs differ from the training inputs.

nlp
Tokenization || Tokenization splits text into the units a model reads.
Subword tokenization (BPE, WordPiece, SentencePiece) || Subword tokenization breaks rare words into more frequent pieces. The named methods are ways to learn those pieces.
Embeddings (Word2Vec, GloVe, fastText) || An embedding maps a token to a dense vector. The named methods learn those vectors from how tokens occur together.
Contextual embeddings || A contextual embedding depends on the surrounding tokens, so the same word can have different vectors in different sentences.
Language models || A language model assigns probability to token sequences, often by predicting the next token.
Sequence-to-sequence models || A sequence-to-sequence model maps an input sequence to an output sequence.
Named entity recognition (NER) || Named entity recognition labels spans such as people, organizations, places, or dates.
Part-of-speech tagging || Part-of-speech tagging assigns a grammatical category to each token.
Sentiment analysis || Sentiment analysis labels the attitude expressed in a text.
Text classification || Text classification assigns a label to a document or a span.
Machine translation || Machine translation maps text in one language to text in another language.
Question answering || Question answering returns an answer from a question and, usually, a source passage.
Summarization || Summarization writes a shorter text that keeps what matters in the source.
Retrieval-augmented generation (RAG) || Retrieval-augmented generation fetches source text and conditions the generator on that text.

vision
Image classification || Image classification assigns a label to a whole image.
Object detection || Object detection locates instances in an image and labels them, usually with boxes.
Semantic segmentation || Semantic segmentation assigns a class to each pixel and does not separate instances of the same class.
Instance segmentation || Instance segmentation assigns classes to pixels and separates object instances.
Image generation || Image generation samples new images or transforms images with a generative model.
Data augmentation (for images) || Image augmentation applies transforms that should preserve the label, so training sees more variation.
Convolutional filters || A convolutional filter is a small shared kernel applied across a grid.
Pooling layers || A pooling layer shrinks a grid by aggregating each local neighborhood, often by maximum or average.
Vision transformers (ViT) || A vision transformer runs a transformer on a sequence of image patches.

reinforcement
Agent, environment, state, action, reward || In reinforcement learning, an agent chooses actions in an environment, observes a state, and receives a reward.
Markov decision process (MDP) || A Markov decision process is a formal loop of state, action, reward, and transition in which the next state depends on the current state and action.
Policy || A policy maps a state to an action or to a distribution over actions.
Value function || A value function estimates expected return from a state, or from a state and an action.
Q-learning || Q-learning updates an action-value function from sampled transitions, including transitions that did not come from the current policy.
Deep Q-networks (DQN) || A deep Q-network approximates the action-value function with a neural network.
Policy gradient methods || A policy-gradient method updates a parameterized policy with the gradient of expected return.
Actor-critic methods || An actor-critic method learns a policy and a value function together.
Exploration vs exploitation || Exploration tries actions whose outcomes are still uncertain. Exploitation uses the current best estimate.
Reward shaping || Reward shaping adds intermediate rewards to speed learning. A poorly chosen extra reward changes the task the agent learns.
Multi-agent reinforcement learning || Multi-agent reinforcement learning has more than one learning agent in the same environment.

generative
Flow-based models || A flow-based model maps a simple noise distribution through invertible transforms so the exact likelihood can be computed.
Large language models (LLMs) || A large language model is a high-capacity neural language model, usually a transformer, trained on a broad text collection.
Autoregressive models || An autoregressive model factors a sequence into one next-step distribution after another.
Prompt engineering || Prompt engineering chooses the instructions, context, and examples that a fixed model sees at inference. It does not change weights.
In-context learning || In-context learning is a change in the completion that comes from examples in the prompt, without a weight update.
Few-shot learning || Few-shot learning aims to perform a task from a small number of labeled examples.
Zero-shot learning || Zero-shot learning aims to perform a task with no labeled examples of that task.

interpretability
Feature importance || Feature importance ranks inputs by how much they move predictions under a stated method.
Partial dependence plots || A partial dependence plot shows the average prediction as one feature varies while the other features follow the data.
SHAP (SHapley Additive exPlanations) || SHAP assigns each feature a contribution for one prediction using Shapley values.
LIME || LIME explains one prediction by fitting a simple model in a neighborhood around that example.
Attention visualization || Attention visualization displays attention weights. Those weights are not, by themselves, a full explanation of the decision.
Saliency maps || A saliency map shows how sensitive the output is to each input position, such as a pixel or a token.
Counterfactual explanations || A counterfactual explanation names a small change to the input that would have changed the decision.
Model distillation || Model distillation trains a smaller model to match a larger model’s outputs.

fairness
Disparate impact || Disparate impact is a gap in outcomes across groups. The gap can exist even when the rule does not name the group.
Bias mitigation techniques || A bias-mitigation technique changes the data, the training objective, or the threshold to reduce a measured disparity. Using a technique is not proof that the decision is fair.
Data privacy || Data privacy is the limit on what a dataset or a model reveals about a person.
Differential privacy || Differential privacy limits how much one person’s record can change the distribution of a computation’s output.

advanced
Causal graphs || A causal graph draws the assumed cause-and-effect links among variables.
Instrumental variables || An instrumental variable influences which treatment occurs and, under the stated assumptions, affects the outcome only through that treatment.
Survival analysis || Survival analysis models the time until an event, including cases where the event has not yet occurred.
Time series forecasting (ARIMA, Prophet, N-BEATS, Temporal Fusion Transformers) || Time-series forecasting predicts later values of a series from earlier values and related inputs. The named methods are different families of forecasters.
Graph neural networks (GNNs) || A graph neural network updates a node’s representation by passing messages along edges.
Multi-task learning || Multi-task learning trains one model on several related targets at once.
Meta-learning || Meta-learning trains a procedure so that it adapts to a new task from a small amount of new data.
Self-supervised learning || Self-supervised learning trains on targets constructed from the input itself rather than on externally supplied labels.
Contrastive learning || Contrastive learning pulls matched views of one example together and pushes other examples apart.
Active learning || Active learning chooses which unlabeled examples a person should label next.
Semi-supervised learning || Semi-supervised learning trains with a small labeled set and a larger unlabeled set.
Weak supervision || Weak supervision trains from noisy or indirect labels, such as rules or heuristics.
Bayesian methods || A Bayesian method keeps a distribution over parameters and updates that distribution with data.
Gaussian processes || A Gaussian process is a distribution over functions. It is used for regression that also reports uncertainty.
Probabilistic programming || Probabilistic programming specifies a probabilistic model as a program and infers the posterior of its unknowns.
"""

SUPPORT = """
on-call
Pager / page || A page is the alert that reaches the current on-call person. The tool that sends it is a parameter.
On-call load / fairness || On-call load is how many pages and how much interrupted time a person carries. Fairness is whether that load is shared across the rotation.
Alert fatigue || Alert fatigue is the loss of response quality when too many alerts fire, especially alerts that do not require action.
Actionable alert || An actionable alert names a condition a person can respond to with a published step.
Non-actionable alert || A non-actionable alert does not tell the receiver what to do. It is a candidate for deletion or for a better check.
Composite / correlated alerts || A composite alert groups related signals so one incident does not arrive as many pages.
Severity-based routing || Severity-based routing sends a higher rank to a faster path. On this queue the rank orders the work. It does not skip a check and it does not order a halt.

tiers
Tier 0 (self-service) || Tier 0 is a published answer or form the requester can use without a ticket worker.
First-contact resolution (FCR) || First-contact resolution is the share of tickets closed on the first response. It is a support metric. It is not a reason to skip a failed check.
Ticket triage || Ticket triage reads a new ticket, splits mixed asks, and assigns the first published path.
Knowledge base || A knowledge base is published text the queue may cite. A draft page is not a runbook.
Single point of contact || The administration supervisor is the single accountable seat for this queue. The phrase does not create a second team and it does not bypass the product supervisor.

incident
Incident timeline || An incident timeline is the ordered record of what happened, with times.
Status updates / communication plan || A status update tells the people who need to know what is affected and what is known. The communication plan names who sends it.
Major incident || A major incident is the high-severity class that uses the incident path. The rank does not by itself order a halt.
Incident bridge / war room || A bridge is the live channel for an incident. Attendance is not command. Command stays with the incident commander.
Mitigation vs resolution || Mitigation reduces the harm now. Resolution removes the cause. A rollback can mitigate before the cause is known.
Root-cause analysis (RCA) || Root-cause analysis is the write-up of why the incident happened. The Reliability Engineer owns that write-up. This queue does not close an incident by inventing the cause.
Blameless postmortem / after-action review || A blameless postmortem reviews the system and the decisions after an incident. It does not assign personal blame, and it does not change a promise by itself.
Action items / follow-ups || An action item is a later change recorded after an incident. It is not authorization to promote a model during the incident.

reliability
Toil || Toil is operational work that is manual, repetitive, and automatable, and that does not improve the system when it is done by hand.
Toil budget / 50% cap || A toil budget caps how much of a period may be spent on toil. A common engineering target is about half. This organization does not treat that number as a model SLO.
Burn-rate alerting || Burn-rate alerting pages when an error budget is being consumed too quickly. The page does not change the budget.
Training and serving failure modes || A training failure stops or corrupts a run. A serving failure stops or corrupts predictions. Naming the mode does not authorize a retrain or a promotion.
Feature schema drift || Feature schema drift is an unplanned change in feature fields or types between what training used and what serving sends. On this queue it is a handoff, not a quiet cast.
Game day / incident simulation || A game day practices an incident on a safe target. It is not a production promotion and it grants no access.

model-ops
Prediction volume anomaly || A prediction-volume anomaly means the count or rate of predictions left its expected band. It is a signal. It is not by itself a drift finding.
Evaluation or drift ticket || An evaluation or drift ticket asks whether a published score or a monitor still matches the contract. This queue cites the record. It does not retune the threshold.
Endpoint access request || An endpoint access request asks to call a model or read a feature set. The membership runbook handles an existing grant. A wider grant is a handoff.
Inference latency ticket || An inference-latency ticket says predictions are slower than the service objective. This queue cites the objective. It does not raise a quota or change the model.

practice
Blameless culture || A blameless culture reviews the system after a failure. It does not forbid naming the decision that failed.
Problem management (vs incident management) || Problem management works on the underlying cause after or beside an incident. Incident management restores service. They are different records.
Change management || Change management is the general discipline of reviewing a change before it lands. In this organization a model promise still changes only through the model owner.
On-call training / shadowing || Shadowing lets a person follow a shift before holding the pager. It does not add a seat.
Alert audit / hygiene || An alert audit removes or rewrites alerts that are noisy, duplicated, or not actionable.
Postmortem action tracking || Postmortem action tracking keeps each follow-up until it is done or explicitly dropped. Dropping one does not close the incident record.
Support metrics (MTTR, MTTA, ticket volume, FCR rate) || These metrics describe the queue: time to resolve, time to acknowledge, how many tickets, and first-contact resolution. They are not model SLOs. The acknowledgment target is not loosened to improve them.

tools
PagerDuty || PagerDuty is one paging product. Naming it does not select the vendor and does not create a seat.
Opsgenie || Opsgenie is one paging product. Naming it does not select the vendor.
VictorOps / Splunk On-Call || VictorOps, also called Splunk On-Call, is one paging product. Naming it does not select the vendor.
ServiceNow || ServiceNow is one ticket and workflow product. Naming it does not select the queue tool.
Jira Service Management || Jira Service Management is one ticket product. Naming it does not select the queue tool.
Slack / Teams for incident channels || Slack and Teams are chat products that can host an incident channel. The channel is not the incident record.
Status page || A status page publishes service state to consumers. It is not the version announcement and it is not a consumer commitment.
Observability platform (Datadog, Monte Carlo, etc.) || An observability platform shows metrics, logs, and traces. The named products are examples. The platform does not hold incident command and it does not decide drift.
Knowledge base / wiki || A wiki can hold published procedures. A wiki page becomes a runbook only through the administration owner’s decision.
On-call scheduling tools || A scheduling tool builds the rotation calendar. The administration owner still owns the rotation.
"""

# Support bullets whose only definition lives on an in-force note.
REDIRECTS = {
    "Handoff": "shift-handoff",
    "Auto-remediation": "remediation-worker",
    "Tier 3 (T3 / engineering / expert)": "handoff-packet",
    "Severity levels (SEV1, SEV2, SEV3, SEV4)": "escalation-path",
    "Incident commander": "incident-commander",
    "Error budget": "service-level",
    "SLO / SLI": "service-level",
    "Model SLO (availability, latency, drift, calibration)": "service-level",
    "Candidate hold / prediction quarantine": "prediction-quarantine",
    "Playbook": "remediation-worker",
    "Prediction backfill": "remediation-worker",
    "Retrain or prediction-backfill request": "remediation-worker",
    "Downstream decision impact / training lineage": "lineage",
    "Drift breach": "model-monitoring",
    "Feature-contract or signature change request": "training-serving-contract",
    "Consumer notification": "consumer-commitment",
}
