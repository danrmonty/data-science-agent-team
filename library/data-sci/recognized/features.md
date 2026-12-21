# features

Recognized terms. Feature-construction names. The training-serving contract wins where it speaks.

## Feature scaling (standardization, min-max, robust)

id: feature-scaling-standardization-min-max-robust
status: recognized
source_terms:
  - "Feature scaling (standardization, min-max, robust)"

Feature scaling puts numeric inputs on a comparable range. Standardization uses mean and spread. Min-max uses the observed range. Robust scaling uses the median and quartiles.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Encoding categorical variables (one-hot, ordinal, target, embedding)

id: encoding-categorical-variables-one-hot-ordinal-target-embedding
status: recognized
source_terms:
  - "Encoding categorical variables (one-hot, ordinal, target, embedding)"

Encoding turns categories into numbers. One-hot uses indicators. Ordinal encoding uses an order. Target encoding uses the outcome. An embedding learns a vector.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Handling missing values

id: handling-missing-values
status: recognized
source_terms:
  - Handling missing values

A missing-value rule says what the pipeline does when an input is absent. Dropping the row, imputing, and an explicit missing flag are different rules.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Imputation strategies

id: imputation-strategies
status: recognized
source_terms:
  - Imputation strategies

Imputation fills a missing input. Typical fills are a constant, a median, or a prediction from the other inputs.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Feature selection

id: feature-selection
status: recognized
source_terms:
  - Feature selection

Feature selection keeps a subset of inputs and drops the rest.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Feature extraction

id: feature-extraction
status: recognized
source_terms:
  - Feature extraction

Feature extraction builds new inputs from raw inputs, such as components, counts, or embeddings.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Polynomial features

id: polynomial-features
status: recognized
source_terms:
  - Polynomial features

Polynomial features add powers and products of inputs so a linear model can fit curvature.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Interaction features

id: interaction-features
status: recognized
source_terms:
  - Interaction features

An interaction feature combines two or more inputs so their joint effect can be represented.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Binning / discretization

id: binning-discretization
status: recognized
source_terms:
  - Binning / discretization

Binning maps a numeric input onto ordered intervals.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Outlier treatment

id: outlier-treatment
status: recognized
source_terms:
  - Outlier treatment

Outlier treatment is the rule for extreme values: keep them, cap them, remove them, or model them. The rule is not permission to delete inconvenient labels.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Text vectorization (TF-IDF, bag-of-words)

id: text-vectorization-tf-idf-bag-of-words
status: recognized
source_terms:
  - "Text vectorization (TF-IDF, bag-of-words)"

Bag-of-words counts tokens. TF-IDF down-weights tokens that appear in many documents.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Time-based features

id: time-based-features
status: recognized
source_terms:
  - Time-based features

A time-based feature encodes calendar position, age, or time since an event.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Lag features

id: lag-features
status: recognized
source_terms:
  - Lag features

A lag feature is an earlier value of a series, shifted by a fixed number of steps.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.

## Rolling statistics

id: rolling-statistics
status: recognized
source_terms:
  - Rolling statistics

A rolling statistic aggregates a trailing window, for example by mean or sum.

Source: the data-science term list. This entry records the industry word. It grants no seat, gate, or write.
