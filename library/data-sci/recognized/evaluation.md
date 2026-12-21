# evaluation

Recognized terms. Evaluation names that are not the evaluation contract. The contract note wins where it speaks.

## Cross-validation (k-fold, stratified, time-series)

id: cross-validation-k-fold-stratified-time-series
status: recognized
source_terms:
  - "Cross-validation (k-fold, stratified, time-series)"

Cross-validation rotates which slice of the data is held out. Stratified folds keep class rates. Time-series folds do not train on later times.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Nested cross-validation

id: nested-cross-validation
status: recognized
source_terms:
  - Nested cross-validation

Nested cross-validation uses an inner loop to choose settings and an outer loop to estimate the performance of that choice.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Leave-one-out cross-validation

id: leave-one-out-cross-validation
status: recognized
source_terms:
  - Leave-one-out cross-validation

Leave-one-out cross-validation trains on every point but one, and repeats once per point.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Accuracy

id: accuracy
status: recognized
source_terms:
  - Accuracy

Accuracy is the share of predictions whose label matches the recorded label.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Precision

id: precision
status: recognized
source_terms:
  - Precision

Precision is the share of positive predictions that are truly positive.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Recall / sensitivity

id: recall-sensitivity
status: recognized
source_terms:
  - Recall / sensitivity

Recall is the share of true positive labels that the model found.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Specificity

id: specificity
status: recognized
source_terms:
  - Specificity

Specificity is the share of true negative labels that the model correctly rejected.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## F1 score

id: f1-score
status: recognized
source_terms:
  - F1 score

The F1 score is the harmonic mean of precision and recall.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## ROC curve

id: roc-curve
status: recognized
source_terms:
  - ROC curve

A receiver-operating-characteristic curve plots the true-positive rate against the false-positive rate as the decision threshold moves.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## AUC-ROC

id: auc-roc
status: recognized
source_terms:
  - AUC-ROC

AUC-ROC is the area under the ROC curve. It summarizes ranking quality across thresholds.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Precision-recall curve

id: precision-recall-curve
status: recognized
source_terms:
  - Precision-recall curve

A precision-recall curve plots precision against recall as the decision threshold moves.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## AUC-PR

id: auc-pr
status: recognized
source_terms:
  - AUC-PR

AUC-PR is the area under the precision-recall curve. It is the more informative summary when positive labels are rare.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Confusion matrix

id: confusion-matrix
status: recognized
source_terms:
  - Confusion matrix

A confusion matrix counts each pair of predicted class and recorded class.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Log loss / cross-entropy

id: log-loss-cross-entropy
status: recognized
source_terms:
  - Log loss / cross-entropy

Log loss penalizes confident wrong probabilities. Cross-entropy is that penalty for a probabilistic classifier.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Brier score

id: brier-score
status: recognized
source_terms:
  - Brier score

The Brier score is the mean squared gap between a predicted probability and the recorded outcome.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Mean squared error (MSE)

id: mean-squared-error-mse
status: recognized
source_terms:
  - Mean squared error (MSE)

Mean squared error is the mean of squared gaps between prediction and outcome.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Root mean squared error (RMSE)

id: root-mean-squared-error-rmse
status: recognized
source_terms:
  - Root mean squared error (RMSE)

Root mean squared error is the square root of mean squared error, in the units of the outcome.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Mean absolute error (MAE)

id: mean-absolute-error-mae
status: recognized
source_terms:
  - Mean absolute error (MAE)

Mean absolute error is the mean of absolute gaps between prediction and outcome.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## R-squared

id: r-squared
status: recognized
source_terms:
  - R-squared

R-squared is the share of outcome variance explained relative to predicting the mean.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Adjusted R-squared

id: adjusted-r-squared
status: recognized
source_terms:
  - Adjusted R-squared

Adjusted R-squared reduces R-squared when added features do not earn their extra flexibility.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Mean absolute percentage error (MAPE)

id: mean-absolute-percentage-error-mape
status: recognized
source_terms:
  - Mean absolute percentage error (MAPE)

Mean absolute percentage error expresses absolute error as a percentage of the recorded value. It is undefined when that value is zero.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Threshold tuning

id: threshold-tuning
status: recognized
source_terms:
  - Threshold tuning

Threshold tuning chooses a cutoff on an existing score for a stated cost or rate. It does not change trained weights.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Cost-sensitive learning

id: cost-sensitive-learning
status: recognized
source_terms:
  - Cost-sensitive learning

Cost-sensitive learning trains or decides under unequal costs for different mistakes.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Learning curves

id: learning-curves
status: recognized
source_terms:
  - Learning curves

A learning curve plots a score against training-set size or against training progress.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Validation curves

id: validation-curves
status: recognized
source_terms:
  - Validation curves

A validation curve plots a score against one model setting.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.
