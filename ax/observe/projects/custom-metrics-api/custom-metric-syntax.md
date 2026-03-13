---
title: "Arize Query Language Syntax"
source: "https://arize.com/docs/ax/observe/projects/custom-metrics-api/custom-metric-syntax"
---

# [​](#arize-query-language-syntax) Arize Query Language Syntax

## [​](#custom-metric-syntax-overview) Custom Metric Syntax Overview

Custom metrics use an Arize SQL-like query language.


```shiki
SELECT
< AGG_FUNC | METRIC_FUNC >(exprs)
[FILTER (WHERE exprs)]
[CASE WHEN ...END ]
[ <OPERATOR> { < AGG_FUNC | ARIZE_METRIC >(exprs) | constant }]  …
FROM model
[WHERE (exprs) ]
```

### [​](#select) `SELECT`

Every query starts with a `SELECT` statement.

### [​](#from) `FROM`

The `FROM` statement should be`FROM model`, where `model` refers to the model that the custom metric was created under.

### [​](#constants) Constants

A constant can be a number or string. Strings use single quotes like this: `'this is a string'`. Numbers can be floats or integers.

### [​](#expressions) Expressions


```shiki
dimension
constant
[ dimension | constant | (exprs) ] <OPERATOR> [ dimension | constant | (exprs) ]
```

An expression is a statement composed of simple math or boolean operators. An expression does not have an aggregation function within it. Expressions can include nested expressions, for example, A \* (B + C). Expressions return the same number of rows as those that go into it.

### [​](#dimensions) Dimensions

A dimension is any feature, tag, prediction, actual, or span property of a model. A dimension can either be of type string or of type numeric.

### [​](#comments) Comments

Comments can be added to your query in one of two ways:
Single line comment (shortcut is `CMD + /`)


```shiki
-- This is a single line comment
```

Multi-line comments


```shiki
/* This
 * is a
 * multiline comment
 */
```