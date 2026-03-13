---
title: "Projects"
source: "https://arize.com/docs/api-clients/typescript/version-1/client-resources/projects"
---

## [​](#list-projects) List Projects


```shiki
import { listProjects } from "@arizeai/ax-client";

const projects = await listProjects({
  spaceId: "your_space_id",
  limit: 10,
});
```

## [​](#create-a-project) Create a Project


```shiki
import { createProject } from "@arizeai/ax-client";

const project = await createProject({
  spaceId: "your_space_id",
  name: "your_project_name",
});
```

## [​](#get-a-project) Get a Project


```shiki
import { getProject } from "@arizeai/ax-client";

const project = await getProject({ projectId: "your_project_id" });
```

## [​](#delete-a-project) Delete a Project


```shiki
import { deleteProject } from "@arizeai/ax-client";

await deleteProject({
  projectId: "your_project_id",
});
```