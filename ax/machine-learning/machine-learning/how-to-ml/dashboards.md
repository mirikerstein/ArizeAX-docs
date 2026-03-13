---
title: "Dashboards"
source: "https://arize.com/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards"
---

## [​](#when-to-use-dashboards) When To Use Dashboards

Dashboard are a powerful tool for teams to easily view, share, and compare key model health metrics. Explore the dashboard [widget](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards/widgets) and [templates](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards/templates) pages to dive into dashboard use cases for your ad hoc analysis.

## ✅ Check Key Metrics Daily

*Suggested templates: Top Features, Feature Slice Performance, Feature
Drift*.

## 🔍 Investigate Root Causes

*Suggested templates: Regression, Classification, Ranking Performance,
Pre-Production Performance*

## 📈 Identify Trends

*Suggested templates: Compare A/B, Production vs. Training, Drift Monitors*

#### [​](#sharing-dashboards-with-your-team) Sharing Dashboards With Your Team

Share dashboards across teams to easily communicate ML model analytics. Simply copy the dashboard URL to share with your team.

## [​](#how-to-create-a-dashboard) How To Create A Dashboard

Dashboards are composed of [widgets](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards/widgets) that you can assemble from scratch or create via pre-existing [templates](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards/templates).
Learn how to create a new dashboard below.


##

[**Create A Dashboard Via
UI**](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards#create-a-dashboard-via-ui)

##

[**Create A Dashboard Via
GraphQL**](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards#create-a-dashboard-via-graphql)

##

[**Export Data From A Dashboard
Widget**](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards#export-data-from-a-dashboard-widget)

## [​](#create-a-dashboard-via-ui) Create A Dashboard via UI

#### [​](#step-1-pick-a-template) Step 1: Pick A Template

Use a template to easily create a new dashboard view. Learn more about templates [here](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards/templates).

#### [​](#step-2-specify-model-parameters) Step 2: Specify Model Parameters

Fill in your dashboard name, model, and other required fields.

#### [​](#step-3-edit-&-add-widgets) Step 3: Edit & Add Widgets

Edit and add new widgets to customize your dashboard. Learn more about how to use widgets [here](/docs/ax/machine-learning/machine-learning/how-to-ml/dashboards/widgets).

## [​](#create-a-dashboard-via-graphql) Create A Dashboard via GraphQL

Programmatically create any dashboard using `CreateDashboardFromTemplateMutationInput` in the [GraphQL explorer](/docs/ax/graphql-reference).


```shiki
mutation {
  createDashboardFromTemplate(input: {
    name: "example monitor dashboard",
    modelId: "example1id", #add cooresponding model id
    modelVersionIds: [],
    modelBId: "",
    modelBVersionIds: [],
    template: driftMonitor, #select template
    positiveClass: null,
    featureValues: [],
    numSlices: 0,
    monitorIds: [],

  }) {
    dashboard {
      id
      monitorLineChartWidgets{
        edges{
          node{
            monitor{
              ...on WidgetMonitor{
                id
                name
              }
            }
          }
        }
      }
    }
  }
}
```

## [​](#export-data-from-a-dashboard-widget) Export Data From A Dashboard Widget

Export dashboard data to[Phoenix](https://arize.com/docs/phoenix) or a notebook for detailed analysis

Questions? Email us at [support@arize.com](mailto::support@arize.com) or [Slack us](https://arize-ai.slack.com/) in the #arize-support channel