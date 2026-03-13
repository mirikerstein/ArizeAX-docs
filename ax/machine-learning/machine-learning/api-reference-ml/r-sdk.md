---
title: "R SDK"
source: "https://arize.com/docs/ax/machine-learning/machine-learning/api-reference-ml/r-sdk"
---

Use the Arize R package to monitor machine learning predictions to observe your machine learning models and their features, predicted labels, and actual labels with just few lines of code.

## [​](#installing-the-package) Installing the package


```shiki
install.packages("devtools")
devtools::install_github("Arize-ai/client_r")
library(arize)
```

Arize R SDK requires R Version >= R 4.1.2

## [​](#instrumenting-your-model) Instrumenting your model

* [Client$new()](/docs/ax/machine-learning/machine-learning/api-reference-ml/r-sdk/clientusdnew)- initialize the client used to publish predictions