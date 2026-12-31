# Awesome Cloud Native [![Awesome](https://awesome.re/badge.svg)](https://github.com/sindresorhus/awesome)

> A curated list of open-source cloud native tools, software, and tutorials.
>

Cloud Native is a behavior and design philosophy. At its essence, any behavior or approach that improves resource utilization and application delivery efficiency in the cloud is called Cloud Native.

## Table of Contents

- [AI & Machine Learning Platforms](#ai--machine-learning-platforms)
- [API Design & Documentation](#api-design--documentation)
- [API Gateways & Proxies](#api-gateways--proxies)
- [Build & Packaging Automation](#build--packaging-automation)
- [Cluster Provisioning & Lifecycle](#cluster-provisioning--lifecycle)
- [Configuration & Policy Automation](#configuration--policy-automation)
- [Continuous Delivery & GitOps](#continuous-delivery--gitops)
- [Cost & Governance](#cost--governance)
- [Dashboards & Portals](#dashboards--portals)
- [Data Processing & Analytics](#data-processing--analytics)
- [Data Protection & Backup](#data-protection--backup)
- [Databases](#databases)
- [Developer Workspaces & Productivity](#developer-workspaces--productivity)
- [Diagnostics & Troubleshooting](#diagnostics--troubleshooting)
- [Edge & IoT](#edge--iot)
- [Kubernetes Operators](#kubernetes-operators)
- [Load Balancing & Ingress](#load-balancing--ingress)
- [Logging](#logging)
- [Networking & Connectivity](#networking--connectivity)
- [Networking Utilities](#networking-utilities)
- [Observability & Monitoring](#observability--monitoring)
- [Reliability & Chaos Engineering](#reliability--chaos-engineering)
- [RPC Frameworks](#rpc-frameworks)
- [Runtimes & Platforms](#runtimes--platforms)
- [Security & Compliance](#security--compliance)
- [Serverless Platforms](#serverless-platforms)
- [Service Discovery & Registry](#service-discovery--registry)
- [Service Mesh](#service-mesh)
- [Storage & Data Management](#storage--data-management)
- [Streaming & Messaging](#streaming--messaging)
- [Testing & Conformance](#testing--conformance)
- [Tracing & Profiling](#tracing--profiling)
- [Tutorials & Learning](#tutorials--learning)
- [Workload Orchestration & Scheduling](#workload-orchestration--scheduling)

## AI & Machine Learning Platforms

- [allennlp](https://github.com/allenai/allennlp) - An open-source NLP research library, built on PyTorch.
- [caffe2](https://github.com/facebookarchive/caffe2) - Caffe2 is a lightweight, modular, and scalable deep learning framework.
- [elasticdl](https://github.com/sql-machine-learning/elasticdl) - Kubernetes-native Deep Learning Framework.
- [h2o-3](https://github.com/h2oai/h2o-3) - Open Source Fast Scalable Machine Learning API For Smarter Applications (Deep Learning, Gradient Boosting, Random Forest, Generalized Linear Modeling (Logistic Regression, Elastic Net), K-Means, PCA, Stacked Ensembles.)
- [jina](https://github.com/jina-ai/jina) - Cloud-native neural search framework for 𝙖𝙣𝙮 kind of data.
- [keras](https://github.com/keras-team/keras) - Keras is a high-level neural networks API, written in Python and capable of running on top of TensorFlow, CNTK, or Theano.
- [kserve](https://github.com/kserve/kserve) - Standardized Serverless ML Inference Platform on Kubernetes.
- [kubedl](https://github.com/kubedl-io/kubedl) - Run your deep learning workloads on Kubernetes more easily and efficiently.
- [kubeflow](https://github.com/kubeflow/kubeflow) - Machine Learning Toolkit for Kubernetes.
- [leaf](https://github.com/autumnai/leaf) - Open Machine Intelligence Framework for Hackers. (GPU/CPU).
- [paddlepaddle](https://github.com/PaddlePaddle/Paddle) - PArallel Distributed Deep LEarning: Machine Learning Framework from Industrial Practice, providing high-performance single-machine, distributed training and cross-platform deployment for deep learning and machine learning.
- [predictionio](https://github.com/apache/predictionio) - PredictionIO, a machine learning server for developers and ML engineers.
- [pytorch](https://github.com/pytorch/pytorch) - Tensors and Dynamic neural networks in Python with strong GPU acceleration.
- [seldon-core](https://github.com/SeldonIO/seldon-core) - A framework to deploy, manage and scale your production machine learning to thousands of models.
- [tensorflow](https://github.com/tensorflow/tensorflow) - Computation using data flow graphs for scalable machine learning.
- [vivacious-cli](https://github.com/Viavcious-cloud/vivacious-cli) - Preflight CUDA memory validation and unified multi-cloud GPU orchestrator for cloud-native model training.

[↑ Back to top](#table-of-contents)

## Data Processing & Analytics

- [fast-data-dev](https://github.com/lensesio/fast-data-dev) - Kafka Docker for development. Kafka, Zookeeper, Schema Registry, Kafka-Connect, Landoop Tools, 20+ connectors.
- [filament](https://github.com/galaxy-io/filament) - Open-source data replication engine written in Go that deploys on Kubernetes with Helm and moves data between databases, APIs, queues and warehouses using full, incremental or CDC replication.
- [pachyderm](https://github.com/pachyderm/pachyderm) - Reproducible Data Science at Scale!
- [spark](https://github.com/apache-spark-on-k8s/spark) - Apache Spark enhanced with native Kubernetes scheduler back-end.
- [spark-on-kubernetes-helm](https://github.com/jahstreet/spark-on-kubernetes-helm) - Spark on Kubernetes infrastructure Helm charts repo.
- [sqlflow](https://github.com/sql-machine-learning/sqlflow) - Brings SQL and AI together.
- [v6d](https://github.com/alibaba/v6d) - vineyard (v6d), an in-memory immutable data manager.
- [wallaroo](https://github.com/WallarooLabs/wallaroo) - Ultrafast and elastic data processing.

[↑ Back to top](#table-of-contents)

## API Gateways & Proxies

- [alb](https://github.com/alauda/alb) - ALB (Another Load Balancer) is a Kubernetes Gateway powered by OpenResty with years of production experience from Alauda.
- [apisix](https://github.com/apache/apisix) - The Cloud-Native API Gateway.
- [batch-processing-gateway](https://github.com/apple/batch-processing-gateway) - The gateway component to make Spark on K8s much easier for Spark users.
- [bricksllm](https://github.com/bricks-cloud/BricksLLM) - Enterprise-grade API gateway that helps you monitor and impose cost or rate limits per API key. Get fine-grained access control and monitoring per user, application, or environment. Supports OpenAI, Azure OpenAI, Anthropic, vLLM, and open-source LLMs.
- [easegress](https://github.com/megaease/easegress) - A Cloud Native traffic orchestration system.
- [emissary-gateway](https://github.com/emissary-ingress/emissary) - Open source Kubernetes-native API gateway for microservices built on the Envoy Proxy.
- [express-gateway](https://github.com/ExpressGateway/express-gateway) - A microservices API Gateway built on top of ExpressJS.
- [gateway](https://github.com/envoyproxy/gateway) - Manages Envoy Proxy as a standalone or Kubernetes-based application gateway.
- [gloo](https://github.com/solo-io/gloo) - The Feature-rich, Kubernetes-native, Next-Generation API Gateway Built on Envoy.
- [hango-gateway](https://github.com/hango-io/hango-gateway) - Hango API Gateway, build on Envoy & Istio.
- [haproxy-ingress](https://github.com/jcmoraisjr/haproxy-ingress) - HaProxy Ingress.
- [higress](https://github.com/alibaba/higress) - Next-generation Cloud Native Gateway.
- [kong](https://github.com/Kong/kong) - The Microservice API Gateway.
- [litellm](https://github.com/BerriAI/litellm) - Python SDK, Proxy Server (LLM Gateway) to call 100+ LLM APIs in OpenAI format - [Bedrock, Azure, OpenAI, VertexAI, Cohere, Anthropic, Sagemaker, HuggingFace, Replicate, Groq].
- [lura](https://github.com/luraproject/lura) - Ultra performant API Gateway with middlewares. A project hosted at The Linux Foundation.
- [nginx-gateway-fabric](https://github.com/nginxinc/nginx-gateway-fabric) - NGINX Gateway Fabric provides an implementation for the Gateway API using NGINX as the data plane.
- [ocelot](https://github.com/ThreeMammals/Ocelot) - .NET core API Gateway.
- [orange](https://github.com/orlabs/orange) - OpenResty/Nginx Gateway for API Monitoring and Management.
- [sbproxy](https://github.com/soapbucket/sbproxy) - Single-binary AI gateway and reverse proxy with 103+ LLM providers, cost-based routing, rate limiting, and declarative YAML configuration.
- [tyk](https://github.com/TykTechnologies/tyk) - Tyk Open Source API Gateway written in Go, supporting REST, GraphQL, TCP and gRPC protocols.

[↑ Back to top](#table-of-contents)

## Continuous Delivery & GitOps

- [argo](https://github.com/argoproj/argo) - Get stuff done with container-native workflows for Kubernetes.
- [argo-cd](https://github.com/argoproj/argo-cd/) - Declarative continuous deployment for Kubernetes.
- [argo-rollouts](https://github.com/argoproj/argo-rollouts) - Progressive delivery controller for blue-green, canary, and experiments on Kubernetes.
- [argocd-gitops-updater-action](https://github.com/drumandbytes/argocd-gitops-updater-action) - GitHub Action that opens pull requests bumping Helm chart and container image versions in Argo CD and Kustomize GitOps repos.
- [arkade](https://github.com/alexellis/arkade) - Kubernetes apps for developers.
- [armada](https://github.com/att-comdev/armada) - A python orchestrator for a installing, upgrading, and managing a collection of helm charts, dependencies, and values overrides.
- [autoapply](https://github.com/autoapply/autoapply) - Automatically apply changes from a git repository to Kubernetes.
- [ballerina-lang](https://github.com/ballerina-platform/ballerina-lang) - Ballerina is a new programming language for integration built on a sequence diagram metaphor.
- [beetle](https://github.com/Clivern/Beetle) - Kubernetes multi-cluster deployment automation service.
- [binderhub](https://github.com/jupyterhub/binderhub) - Run your code in the cloud, with technology so advanced, it feels like magic!
- [build](https://github.com/knative/build) - A Kubernetes-native Build resource.
- [capact](https://github.com/capactio/capact) - A framework to manage applications and infrastructure in a unified way.
- [carvel](https://github.com/carvel-dev/carvel) - Carvel provides a set of reliable, single-purpose, composable tools that aid in your application building, configuration, and deployment to Kubernetes. This repo contains information regarding the Carvel open-source community.
- [cdk8s](https://github.com/awslabs/cdk8s) - Define Kubernetes native apps and abstractions using object-oriented programming.
- [cds](https://github.com/ovh/cds) - Enterprise-Grade Continuous Delivery & DevOps Automation Open Source Platform.
- [charitify](https://github.com/kubepack/chartify) - Generate Helm Charts from Kubernetes objects.
- [circleci](https://github.com/circleci) - Continuous Integration and Deployment.
- [cloudbase-framework](https://github.com/Tencent/cloudbase-framework) - 🚀 A front-end and back-end integrated deployment tool 🔥 One-click deploy to serverless architecture.
- [cnab-spec](https://github.com/cnabio/cnab-spec) - Cloud Native Application Bundle Specification.
- [commandeer](https://github.com/commandeer/open) - Cloud management desktop app for macOS, Windows, and Linux.
- [containerops](https://github.com/Huawei/containerops) - DevOps Orchestration Platform.
- [conveyor](https://github.com/open-ug/conveyor) - Conveyor CI is an extensible Software Framework/Engine for building CI/CD Platforms.
- [couler](https://github.com/couler-proj/couler) - Unified Interface for Constructing and Managing Workflows
- [crane](https://github.com/Dataman-Cloud/crane) - Yet another control plane based on docker built-in swarmkit.
- [cross-cloud](https://github.com/crosscloudci/cross-cloud) - Cross Cloud Continuous Integration.
- [crossplane](https://github.com/crossplane/crossplane) - An Open Source Multicloud Control Plane.
- [cue](https://github.com/cuelang/cue) - Validate and define text-based and dynamic configuration.
- [cyclone](https://github.com/caicloud/cyclone) - Powerful workflow engine and end-to-end pipeline solutions implemented with native Kubernetes resources.
- [dagger](https://github.com/dagger/dagger) - A programmable CI/CD engine that runs your pipelines in containers.
- [devstream](https://github.com/devstream-io/devstream) - DevStream: the open-source DevOps toolchain manager (DTM).
- [devtron](https://github.com/devtron-labs/devtron) - Software Delivery Workflow For Kubernetes
- [draft](https://github.com/azure/draft) - A tool for developers to create cloud-native applications on Kubernetes.
- [drone](https://github.com/drone/drone) - Drone is a Continuous Delivery platform built on Docker, written in Go.
- [erda](https://github.com/erda-project/erda) - An enterprise-grade application building, deploying, monitoring platform (An iPaaS).
- [fabric8](https://github.com/fabric8io/fabric8) - fabric8 is an open source microservices platform based on Docker, Kubernetes and Jenkins.
- [flagger](https://github.com/weaveworks/flagger) - Progressive delivery Kubernetes operator (Canary, A/B Testing and Blue/Green deployments) .
- [flux](https://github.com/fluxcd/flux) - A tool for turning container images into running Kubernetes services.
- [garden](https://github.com/garden-io/garden) - Development orchestrator for Kubernetes, containers and serverless functions.
- [gitkube](https://github.com/hasura/gitkube) - Gitkube: Build and deploy docker images to Kubernetes using git push.
- [gockerize](https://github.com/redbooth/gockerize) - Package golang service into minimal docker containers.
- [habitus](https://github.com/cloud66-oss/habitus) - A build flow tool for Docker.
- [heighliner](https://github.com/h8r-dev/heighliner) - An app development platform using cloud native stacks.
- [helm](https://github.com/helm/helm) - The Kubernetes Package Manager.
- [helm-dashboard](https://github.com/komodorio/helm-dashboard) - The missing UI for Helm - visualize your releases.
- [helm-kanvas-snapshot](https://github.com/meshery/helm-kanvas-snapshot) - A Plugin that generates a visual snapshot of Helm charts.
- [helmfile](https://github.com/roboll/helmfile) - Deploy Kubernetes Helm Charts.
- [helmsman](https://github.com/Praqma/helmsman) - Helm Charts as Code.
- [hiboot](https://github.com/hidevopsio/hiboot) - Hiboot is a high performance web and cli application framework with dependency injection support.
- [hub](https://github.com/artifacthub/hub) - Find, install and publish Cloud Native packages
- [hygieia](https://github.com/Hygieia/Hygieia) - CapitalOne DevOps Dashboard.
- [hyscale](https://github.com/hyscale/hyscale) - All things HyScale.
- [jenkins](https://github.com/jenkinsci/jenkins) - Jenkins automation server.
- [jib](https://github.com/GoogleContainerTools/jib) - Build container images for your Java applications.
- [jsonnet](https://github.com/google/jsonnet) - Jsonnet - The data templating language.
- [jx](https://github.com/jenkins-x/jx) - A command line tool for installing and working with Jenkins X.
- [kaniko](https://github.com/GoogleContainerTools/kaniko) - Build Container Images In Kubernetes.
- [kapp](https://github.com/carvel-dev/kapp) - kapp is a simple deployment tool focused on the concept of "Kubernetes application" — a set of resources with the same label.
- [kargo](https://github.com/akuity/kargo) - Application lifecycle orchestration.
- [kcl](https://github.com/kcl-lang/kcl) - KCL is a constraint-based record & functional language mainly used in configuration and policy scenarios. (CNCF Sandbox Project).
- [kd](https://github.com/UKHomeOffice/kd) - Minimalistic kubernetes resources deployment tool with templating.
- [kdo](https://github.com/stepro/kdo) - Deployless Development on Kubernetes.
- [kedge](https://github.com/kedgeproject/kedge) - Kedge - Concise Application Definition for Kubernetes.
- [kenyata](https://github.com/spinnaker/kayenta) - Automated Canary Service.
- [keptn](https://github.com/keptn/keptn) - Keptn is a control-plane for continuous delivery and operations enable cloud-native applications to run autonomously.
- [klotho](https://github.com/klothoplatform/klotho) - Write AWS applications at lightning speed.
- [ko](https://github.com/ko-build/ko) - Build and deploy Go applications on Kubernetes.
- [kompose](https://github.com/kubernetes/kompose) - Go from Docker Compose to Kubernetes.
- [kpt](https://github.com/GoogleContainerTools/kpt) - Kpt is a toolkit to help you manage, manipulate, customize, and apply Kubernetes Resource configuration data files.
- [krane](https://github.com/Shopify/krane) - A command-line tool that helps you ship changes to a Kubernetes namespace and understand the result.
- [kubeapps](https://github.com/kubeapps/kubeapps) - A web-based UI for deploying and managing applications in Kubernetes clusters.
- [kubegen](https://github.com/errordeveloper/kubegen) - Kubegen – simple way to describe Kubernetes resources.
- [kubevela](https://github.com/oam-dev/kubevela) - Make shipping applications more enjoyable.
- [kusion](https://github.com/KusionStack/kusion) - A compile-to-cloud technology stack with tool chains and engine.
- [kustomize](https://github.com/kubernetes-sigs/kustomize) - Customization of kubernetes YAML configurations.
- [kzero](https://github.com/hrodrig/kzero) - Declarative Kubernetes down/up/reset CLI for bastion maintenance playbooks with dry-run and notify.
- [lastbackend](https://github.com/lastbackend/lastbackend) - Container orchestration with CI&CD, cli and amazing UI.
- [meshery](https://github.com/meshery/meshery) - A open source cloud native manager that enables the design and management of all Kubernetes-based infrastructure and applications (multi-cloud).
- [mkit](https://github.com/darkbitio/mkit) - MKIT is a Managed Kubernetes Inspection Tool that validates several common security-related configuration settings of managed Kubernetes cluster objects and the workloads/resources running inside the cluster.
- [monday](https://github.com/eko/monday) - A dev tool for microservice developers that run local applications and/or forward some others from Kubernetes or over SSH.
- [move2kube](https://github.com/konveyor/move2kube) - A tool to help users migrate their apps from legacy platforms like Cloud Foundry to Kubernetes and Openshift. Analyses the application source code and generates Kubernetes YAMLs, Helm Charts, Tekton Pipelines, etc. The analysis and generation can be heavily customized to produce the exact output that you want.
- [opencompose](https://github.com/redhat-developer/opencompose) - A higher level abstraction for Kubernetes Resource.
- [opentofu](https://github.com/opentofu/opentofu) - OpenTofu lets you declaratively manage your cloud infrastructure.
- [oxid](https://github.com/ops0-ai/oxid) - Infrastructure as code engine that runs Terraform and OpenTofu configurations with per-resource state rows and locks in SQLite or PostgreSQL.
- [pipecd](https://github.com/pipe-cd/pipecd) - The One CD for All {applications, platforms, operations} - Complete and unified CD to deploy any application to any platform
- [pipeline](https://github.com/banzaicloud/pipeline) - REST API to provision or reuse managed Kubernetes clusters in the cloud and deploy cloud native apps.
- [pipeline](https://github.com/tektoncd/pipeline) - A cloud-native Pipeline resource.
- [pulumi](https://github.com/pulumi/pulumi) - A multi-language, multi-cloud development platform -- your code, your cloud, your team.
- [qbec](https://github.com/splunk/qbec) - Configure kubernetes objects on multiple clusters using jsonnet.
- [qovery](https://github.com/Qovery/qovery-skills) - Enterprise Kubernetes management platform for deploying applications, databases, Helm charts, and Terraform modules on AWS, GCP, Azure, and Scaleway. Includes Terraform provider, CLI, API, and AI Agent Skill.
- [radius](https://github.com/radius-project/radius) - Radius is a cloud-native, portable application platform that makes app development easier for teams building cloud-native apps.
- [screwdriver](https://github.com/screwdriver-cd/screwdriver) - An open source build platform designed for continuous delivery.
- [sealer](https://github.com/alibaba/sealer) - Seal your applications all dependencies and kubernetes into CloudImage! Build Deliver and Run user-defined clusters in one command.
- [skaffold](https://github.com/GoogleContainerTools/skaffold) - Easy and Repeatable Kubernetes Development.
- [smith](https://github.com/oracle/Smith) - Smith: A microcontainer builder.
- [source-to-image](https://github.com/openshift/source-to-image) - A tool for building/building artifacts from source and injecting into docker images.
- [spec](https://github.com/oam-dev/spec) - The Open Application Model specification.
- [spec](https://github.com/score-spec/spec) - The score specification file.
- [spegel](https://github.com/spegel-org/spegel) - Stateless cluster local OCI registry mirror.
- [spinnaker](https://github.com/spinnaker/spinnaker) - Spinnaker is an open source, multi-cloud continuous delivery platform for releasing software changes with high velocity and confidence.
- [tenv](https://github.com/tofuutils/tenv) - OpenTofu / Terraform / Terragrunt and Atmos version manager.
- [terraform](https://github.com/hashicorp/terraform) - Terraform is a tool for building, changing, and combining infrastructure safely and efficiently.
- [tilt](https://github.com/tilt-dev/tilt) - A multi-service dev environment for teams on Kubernetes.
- [timoni](https://github.com/stefanprodan/timoni) - Timoni is a package manager for Kubernetes, powered by CUE and inspired by Helm.
- [waypoint](https://github.com/hashicorp/waypoint) - A tool to build, deploy, and release any application on any platform.
- [werf](https://github.com/werf/werf) - The CLI tool gluing Git, Docker, Helm, and Kubernetes with any CI system to implement CI/CD and Giterminism.
- [wing](https://github.com/winglang/wing) - A cloud-oriented programming language that allows developers to build distributed systems, leveraging cloud services as first-class citizens.
- [woodpecker](https://github.com/laszlocph/woodpecker) - Fork of drone.io v0.8 since drone is not fully opensource anymore.
- [zadig](https://github.com/koderover/zadig) - Zadig is a cloud native, distributed, developer-oriented continuous delivery product.

[↑ Back to top](#table-of-contents)

## Build & Packaging Automation

- [buildx](https://github.com/docker/buildx) - Docker CLI plugin for extended build capabilities with BuildKit.
- [container-structure-test](https://github.com/GoogleContainerTools/container-structure-test) - Validate the structure of your container images.
- [docker-pushrm](https://github.com/christian-korneck/docker-pushrm) - A Docker CLI plugin that that lets you push the README.md file from the current directory to Docker Hub. Also supports Quay and Harbor.
- [docker-wine](https://github.com/scottyhardy/docker-wine) - Docker image that includes Wine and Winetricks for running Windows applications on Linux and macOS.
- [dockerized](https://github.com/datastack-net/dockerized) - Run popular commandline tools within docker.
- [drydock](https://github.com/CodesWhat/drydock) - Watch running containers for image updates and apply them through policies and approvals.
- [kpack](https://github.com/pivotal/kpack) - Kubernetes Native Container Build Service.
- [kuberlr](https://github.com/flavio/kuberlr) - A tool that simplifies the management of multiple versions of kubectl.
- [layersmith](https://github.com/r0lfi/layersmith) - Build OCI images with Docker or Podman through a self-hosted web UI, TUI, or CLI, with editable Containerfiles and air-gap bundles.
- [packer](https://github.com/hashicorp/packer) - Packer is a tool for creating identical machine images for multiple platforms from a single source configuration.
- [skopeo](https://github.com/containers/skopeo) - Work with remote images registries - retrieving information, images, signing content.
- [tini](https://github.com/krallin/tini) - A tiny but valid `init` for containers.
- [watchtower](https://github.com/openserbia/watchtower) - Automatically update running Docker containers.

[↑ Back to top](#table-of-contents)

## Configuration & Policy Automation

- [ansible](https://github.com/ansible/ansible) - Ansible is a radically simple IT automation platform that makes your applications and systems easier to deploy. Avoid writing scripts or custom code to deploy and update your applications — automate in a language that approaches plain English, using SSH, with no agents to install on remote systems.
- [ax-lint](https://github.com/royalpinto007/ax-lint) - Linter for Google AX manifests that checks Kubernetes-style YAML for contract errors plus policy warnings, offline and CI-ready.
- [container-transform](https://github.com/micahhausler/container-transform) - Transforms docker-compose, ECS, and Marathon configurations.
- [datree](https://github.com/datreeio/datree) - CLI tool that automatically scans Kubernetes manifests and Helm charts to ensure they follow best practices as well as your organization’s policies.
- [gatekeeper](https://github.com/open-policy-agent/gatekeeper) - Enforce Kubernetes admission policies using Open Policy Agent constraints.
- [k8s-namespace-sync](https://github.com/somaz94/k8s-namespace-sync) - Kubernetes operator that copies Secrets and ConfigMaps from a source namespace to other namespaces and keeps them in sync, including namespaces created later, with glob filters on resource names.
- [kadet-hub](https://github.com/kadet-hub/registry) - Catalog of Kapitan generators that render Kubernetes manifests and Terraform, published to ghcr.io as signed OCI artifacts with SLSA provenance.
- [kapitan](https://github.com/kapicorp/kapitan) - Inventory-driven configuration generator for Kubernetes and infrastructure, using Jsonnet, Jinja2, Kadet, Helm, Kustomize, and CUE inputs.
- [kcg](https://github.com/bit-cloner/kcg) - Kubernetes config generator.
- [ksonnet](https://github.com/ksonnet/ksonnet) - A CLI-supported framework that streamlines writing and deployment of Kubernetes configurations to multiple clusters.
- [ksonnet-lib](https://github.com/ksonnet/ksonnet-lib) - (technical preview) Simplify working with Kubernetes.
- [ktmpl](https://github.com/InQuicker/ktmpl) - Parameterized templates for Kubernetes manifests.
- [kube-linter](https://github.com/stackrox/kube-linter) - KubeLinter is a static analysis tool that checks Kubernetes YAML files and Helm charts to ensure the applications represented in them adhere to best practices.
- [kubecfg](https://github.com/bitnami/kubecfg) - A tool for managing complex enterprise Kubernetes environments as code.
- [kubewarden](https://github.com/kubewarden/kubewarden-controller) - Policy as code for Kubernetes powered by WebAssembly modules.
- [microconfig](https://github.com/microconfig/microconfig) - Modern and simple way of microservice configuration management.
- [openfeature](https://github.com/open-feature/spec) - Vendor-neutral feature flag standard and SDKs for cloud native apps.
- [pluto](https://github.com/FairwindsOps/pluto) - A cli tool to help discover deprecated apiVersions in Kubernetes.
- [reloader](https://github.com/stakater/Reloader) - A Kubernetes controller to watch changes in ConfigMap and Secrets and do rolling upgrades on Pods with their associated Deployment, StatefulSet, DaemonSet and DeploymentConfig.
- [unleash](https://github.com/Unleash/unleash) - Open-source feature management platform to decouple deploy from release and enable continuous delivery safely.

[↑ Back to top](#table-of-contents)

## Cluster Provisioning & Lifecycle

- [claudie](https://github.com/berops/claudie) - Cloud-agnostic managed Kubernetes.
- [cloud-native-sandbox](https://github.com/rootsongjc/cloud-native-sandbox) - Cloud Native Sandbox can help you setup a standalone Kubernetes and Istio environment with Docker on you own laptop.
- [cloudpods](https://github.com/yunionio/cloudpods) - A cloud-native open-source unified multi-cloud and hybrid-cloud platform.
- [cluster-api](https://github.com/kubernetes-sigs/cluster-api) - Kubernetes-style APIs for declaratively managing cluster lifecycle across providers.
- [cluster-lifecycle-manager](https://github.com/zalando-incubator/cluster-lifecycle-manager) - Cluster Lifecycle Manager (CLM) to provision and update multiple Kubernetes clusters.
- [clusternet](https://github.com/clusternet/clusternet) - Managing your Kubernetes clusters (including public, private, edge, etc) as easily as visiting the Internet.
- [eksctl](https://github.com/weaveworks/eksctl) - A CLI for Amazon EKS.
- [fleet](https://github.com/rancher/fleet) - Manage large fleets of Kubernetes clusters.
- [gardener](https://github.com/gardener/gardener) - Kubernetes API server extension and controller manager providing conformant Kubernetes clusters (a.k.a. (off)shoot clusters) as a service (with day-2 ops) on Alibaba, AWS, Azure, GCP, and OpenStack.
- [kind](https://github.com/kubernetes-sigs/kind) - Kubernetes IN Docker - local clusters for testing Kubernetes.
- [kip](https://github.com/elotl/kip) - Virtual-kubelet provider running pods in cloud instances.
- [kops](https://github.com/kubernetes/kops) - Kubernetes Operations (kops) - Production Grade K8s Installation, Upgrades, and Management.
- [ksctl](https://github.com/kubesimplify/ksctl) - A Generic Kubernetes Management CLI tool for multi-cloud Kubernetes clusters.
- [kstone](https://github.com/tkestack/kstone) - Kstone is an etcd management platform, providing cluster management, monitoring, backup, inspection, data migration, visual viewing of etcd data, and intelligent diagnosis.
- [kube-fledged](https://github.com/senthilrch/kube-fledged) - A kubernetes add-on for creating and managing a cache of container images in a kubernetes cluster.
- [kubeadm](https://github.com/kubernetes/kubeadm) - Aggregator for issues filed against kubeadm.
- [kubean](https://github.com/kubean-io/kubean) - Kubernetes lifecycle management operator based on kubespray.
- [kubeasz](https://github.com/easzlab/kubeasz) - Install K8s clusters with Ansible playbooks, explains component interaction principles, simple to use, and unaffected by the network environment in China.
- [kubefirst](https://github.com/kubefirst/kubefirst) - The Kubefirst Open Source Platform.
- [kubernetes-vagrant-centos-cluster](https://github.com/rootsongjc/kubernetes-vagrant-centos-cluster) - Setting up a distributed Kubernetes cluster along with Istio service mesh locally with Vagrant and VirtualBox.
- [kubespray](https://github.com/kubernetes-sigs/kubespray) - Setup a kubernetes cluster also mentioned as kargo.
- [kubeup](https://github.com/kubeup/archon) - Cluster operation the Kubernetes way.
- [microk8s](https://github.com/ubuntu/microk8s) - A kubernetes cluster in a snap.
- [minikube](https://github.com/kubernetes/minikube) - Run Kubernetes locally.
- [sealos](https://github.com/labring/sealos) - Sealos is a Kubernetes distribution offering comprehensive solutions for both public and private clouds.
- [spinifex](https://github.com/mulgadc/spinifex) - Open source AWS-compatible platform for bare-metal, on-prem, and edge deployments. Run EC2, S3, EBS, and VPC-compatible services on your own hardware — no managed cloud required.
- [talos](https://github.com/talos-systems/talos) - A modern OS for Kubernetes.
- [tectonic-installer](https://github.com/coreos/tectonic-installer) - Install a Kubernetes cluster the CoreOS Tectonic Way: HA, self-hosted, RBAC, etcd Operator, and more.
- [tensile-kube](https://github.com/virtual-kubelet/tensile-kube) - A Kubernetes Provider.
- [usernetes](https://github.com/rootless-containers/usernetes) - Kubernetes installable under $HOME, without the root privileges.
- [vagrant](https://github.com/hashicorp/vagrant) - Vagrant is a tool for building and distributing development environments.
- [wksctl](https://github.com/weaveworks/wksctl) - Open Source Weaveworks Kubernetes System.

[↑ Back to top](#table-of-contents)

## Developer Workspaces & Productivity

- [che](https://github.com/eclipse/che) - Eclipse Che: Next-generation Eclipse IDE. Open source workspace server and cloud IDE.
- [client-go](https://github.com/kubernetes/client-go) - Go client for Kubernetes.
- [cloudtty](https://github.com/cloudtty/cloudtty) - A Friendly Kubernetes CloudShell (Web Terminal) !
- [devspace](https://github.com/devspace-cloud/devspace) - Cloud Native Software Development with Kubernetes and Docker - simply run "devspace up" in any of your projects and start coding directly on top of Kubernetes (works with minikube, self-hosted and cloud-based clusters).
- [dockersh](https://github.com/Yelp/dockersh) - A shell which places users into individual docker containers.
- [freshpod](https://github.com/googlecloudplatform/freshpod) - Restart Pods on Minikube automatically on image rebuilds.
- [fubectl](https://github.com/kubermatic/fubectl) - Reduces repetitive interactions with kubectl.
- [go-kubectx](https://github.com/aca/go-kubectx) - 5x-10x faster alternative to kubectx. Uses client-go.
- [k](https://github.com/yggheim/k) - Exec into kubernetes pod easy (via kubectl).
- [kftray](https://github.com/hcavarsan/kftray) - Manage and run multiple kubectl port-forward configurations directly in the menu bar, syncing configurations with git repositories.
- [ksync](https://github.com/ksync/ksync) - Sync files between your local system and a kubernetes cluster.
- [kube-ps1](https://github.com/jonmosco/kube-ps1) - Kubernetes prompt info for bash and zsh.
- [kube-shell](https://github.com/cloudnativelabs/kube-shell) - Kubernetes shell: An integrated shell for working with the Kubernetes CLI.
- [kubebox](https://github.com/astefanutti/kubebox) - Terminal console for Kubernetes clusters.
- [kubectl-tree](https://github.com/ahmetb/kubectl-tree) - kubectl plugin to browse Kubernetes object hierarchies as a tree 🎄 (using? star the repo!)
- [kubefwd](https://github.com/txn2/kubefwd) - Bulk port forwarding Kubernetes services for local development.
- [kubelibrary](https://github.com/devopsspiral/KubeLibrary) - Kubernetes library for Robot Framework.
- [kubeonoff](https://github.com/GambitResearch/kubeonoff) - A simple web UI for managing Kubernetes deployments.
- [kubernetes-client](https://github.com/fabric8io/kubernetes-client) - Java client for Kubernetes & OpenShift 3.
- [kubie](https://github.com/sbstp/kubie) - A more powerful alternative to kubectx and kubens.
- [kvdi](https://github.com/tinyzimmer/kvdi) - A Kubernetes-native Virtual Desktop Infrastructure.
- [macos-vz-kubelet](https://github.com/agoda-com/macOS-vz-kubelet) - Run native macOS workloads on Kubernetes.
- [mindaro](https://github.com/microsoft/mindaro) - Bridge to Kubernetes - for Visual Studio and Visual Studio Code
- [nocalhost](https://github.com/nocalhost/nocalhost) - Nocalhost is Cloud Native Dev Environment.
- [okteto](https://github.com/okteto/okteto) - Local development experience for Kubernetes apps.
- [telepresence](https://github.com/telepresenceio/telepresence) - Local development against a remote Kubernetes or OpenShift cluster.
- [wa](https://github.com/wa-lang/wa/) - The Wa Programming Language: Simple, maintainable, compiled language for developing WebAssembly software.
- [xlskubectl](https://github.com/learnk8s/xlskubectl) - A spreadsheet to control your Kubernetes cluster.

[↑ Back to top](#table-of-contents)

## Diagnostics & Troubleshooting

- [akmatori](https://github.com/akmatori/akmatori) - Self-hosted AIOps platform that investigates Alertmanager, PagerDuty, Grafana, Datadog and Zabbix alerts with LLM agents through Kubernetes, SSH and monitoring tools, and puts risky remediation actions behind human approval.
- [application-profiler](https://github.com/nudgebee/application-profiler) - On-demand profiling agent for Kubernetes workloads that captures flamegraphs, JFR recordings, heap dumps, thread dumps, and pprof without restarting or modifying target pods.
- [crashcart](https://github.com/oracle/crashcart) - CrashCart: sideload binaries into a running container.
- [cri-tools](https://github.com/kubernetes-sigs/cri-tools) - CLI and validation tools for Kubelet Container Runtime Interface (CRI).
- [groot](https://github.com/hrodrig/groot) - Read-only Kubernetes diagnostics CLI that collects pod logs, events, and API context into one .tar.gz archive for incident response and RCA.
- [k8sgpt](https://github.com/k8sgpt-ai/k8sgpt) - Giving Kubernetes Superpowers to everyone.
- [kail](https://github.com/boz/kail) - Kubernetes log viewer.
- [ksniff](https://github.com/eldadru/ksniff) - Kubectl plugin to ease sniffing on Kubernetes pods using tcpdump and Wireshark.
- [kube-capacity](https://github.com/robscott/kube-capacity) - A simple CLI that provides an overview of the resource requests, limits, and utilization in a Kubernetes cluster.
- [kube-lineage](https://github.com/tohjustin/kube-lineage) - A CLI tool to display all dependencies or dependents of an object in a Kubernetes cluster.
- [kube-no-trouble](https://github.com/doitintl/kube-no-trouble) - Easily check your clusters for use of deprecated APIs.
- [kubectl-doctor](https://github.com/emirozer/kubectl-doctor) - Kubectl cluster triage plugin for Kubernetes (brew doctor equivalent).
- [kubectl-trace](https://github.com/iovisor/kubectl-trace) - Schedule bpftrace programs on your kubernetes cluster using the kubectl.
- [kubehandler](https://github.com/gojektech/kubehandler) - A framework for writing Kubernetes controllers.
- [kubeiql](https://github.com/yipeeio/kubeiql) - A GraphQL interface for Kubernetes.
- [kubeletctl](https://github.com/cyberark/kubeletctl) - A client for kubelet.
- [kubeload](https://github.com/Efrat19/kubeload) - Jobs managing K8S operator for IAC-oriented load tests.
- [kubespy](https://github.com/pulumi/kubespy) - Tools for observing Kubernetes resources in real time, powered by Pulumi.
- [kubetap](https://github.com/soluble-ai/kubetap) - Kubectl plugin to interactively proxy Kubernetes Services with ease.
- [kubeutr](https://github.com/mr-karan/kubekutr) - Cookie cutter templating tool for scaffolding K8s manifests.
- [memfree](https://github.com/memfreeme/memfree) - Open Source Hybrid AI Search Engine, Instantly Get Accurate Answers from the Internet, Bookmarks, Notes, and Docs. Support One-Click Deployment.
- [pangolin](https://github.com/dpeckett/pangolin) - An enhanced Horizontal Pod Autoscaler for Kubernetes.
- [releaserun-cli](https://github.com/Releaserun/releaserun-cli) - CLI tool to check Kubernetes manifests for deprecated/removed APIs, scan dependencies for vulnerabilities, and track version lifecycle status.
- [robusta](https://github.com/robusta-dev/robusta) - Open source Kubernetes troubleshooting and automation platform.
- [squash](https://github.com/solo-io/squash) - The debugger for microservices.
- [stern](https://github.com/stern/stern) - Multi pod and container log tailing for Kubernetes.
- [terminus](https://github.com/godaddy/terminus) - Graceful shutdown and Kubernetes readiness / liveness checks for any Node.js HTTP applications.

[↑ Back to top](#table-of-contents)

## Testing & Conformance

- [cloudemu](https://github.com/stackshy/cloudemu) - Local emulator for AWS, Azure, GCP, OCI and Kubernetes APIs that runs as a Docker image, binary or Go library for development and testing
- [jumpstarter](https://github.com/jumpstarter-dev/jumpstarter) - Open source hardware-in-the-loop testing framework with Kubernetes-native device management and CI/CD integration.
- [keploy](https://github.com/keploy/keploy) - Open-source platform for creating safe, isolated production sandboxes for API, integration, and E2E testing.
- [kwok](https://github.com/kubernetes-sigs/kwok) - Kubernetes WithOut Kubelet - Simulates thousands of Nodes and Clusters.
- [seaworthy](https://github.com/cakehappens/seaworthy) - A CLI to verify Kubernetes resource health.
- [sonobuoy](https://github.com/vmware-tanzu/sonobuoy) - Heptio Sonobuoy is a diagnostic tool that makes it easier to understand the state of a Kubernetes cluster by running a set of Kubernetes conformance tests in an accessible and non-destructive manner.
- [test-infra](https://github.com/kubernetes/test-infra) - Test infrastructure for the Kubernetes project.

[↑ Back to top](#table-of-contents)

## Data Protection & Backup

- [ark](https://github.com/vmware-tanzu/velero) - Heptio Ark is a utility for managing disaster recovery, specifically for your Kubernetes cluster resources and persistent volumes. Brought to you by Heptio.
- [dotmesh](https://github.com/dotmesh-io/dotmesh) - Dotmesh (dm) is like git for your data volumes (databases, files etc) in Docker and Kubernetes.
- [k8s-snapshots](https://github.com/miracle2k/k8s-snapshots) - Automatic Volume Snapshots on Kubernetes.
- [stash](https://github.com/stashed/stash) - Backup your Kubernetes Volumes.

[↑ Back to top](#table-of-contents)

## Cost & Governance

- [attune](https://github.com/attune-io/attune) - Kubernetes operator for in-place pod resource right-sizing from Prometheus metrics.
- [burn](https://github.com/tanrikuluozlem/burn) - CLI tool for Kubernetes cost analysis with per-namespace breakdown, real cloud pricing, and AI-powered recommendations.
- [cost-model](https://github.com/kubecost/cost-model) - Cross-cloud cost allocation models for workloads running on Kubernetes.
- [escalator](https://github.com/atlassian/escalator) - Escalator is a batch or job optimized horizontal autoscaler for Kubernetes.
- [gokubedownscaler](https://github.com/caas-team/gokubedownscaler) - Scale down Kubernetes resources and CRDs after work hours, modern rewrite and successor of kube-downscaler.
- [karpenter](https://github.com/aws/karpenter) - Kubernetes Node Autoscaling: built for flexibility, performance, and scalability.
- [kube-downscaler](https://github.com/hjacobs/kube-downscaler) - Scale down Kubernetes deployments after work hours. GoKubeDownscaler is the actively maintained modern successor to this project.
- [lotus](https://github.com/uselotus/lotus) - Open Source Pricing & Packaging Infrastructure for SaaS.
- [opencost](https://github.com/opencost/opencost) - Kubernetes cost monitoring powered by open allocation models.
- [resoto](https://github.com/someengineering/resoto) - Resoto creates an inventory of your cloud, provides deep visibility, and reacts to changes in your infrastructure.

[↑ Back to top](#table-of-contents)

## Networking Utilities

- [dragonfly2](https://github.com/dragonflyoss/Dragonfly2) - Dragonfly is an intelligent P2P based file distribution system.
- [istio-pod-network-controller](https://github.com/sabre1041/istio-pod-network-controller) - Controller to manage Istio Pod Network.
- [k8s-mirror](https://github.com/darkbitio/k8s-mirror) - Creates a local mirror of a Kubernetes cluster in a docker container to support offline reviewing.
- [kconmon](https://github.com/Stono/kconmon) - A Kubernetes node connectivity monitoring tool.
- [kt-connect](https://github.com/alibaba/kt-connect) - Manage and Integration with your Kubernetes dev environment more efficient.
- [netshoot](https://github.com/nicolaka/netshoot) - A Docker + Kubernetes network trouble-shooting swiss-army container.
- [podtnl](https://github.com/narendranathreddythota/podtnl) - A Powerful CLI that makes your pod available to online without exposing a Kubernetes service.
- [tor-controller](https://github.com/kragniz/tor-controller) - Run Tor onion services on Kubernetes.

[↑ Back to top](#table-of-contents)

## API Design & Documentation

- [aglio](https://github.com/danielgtaylor/aglio) - An API Blueprint renderer with theme support that outputs static HTML.
- [drakov](https://github.com/Aconex/drakov) - Mock Server that implements the API Blueprint specification.
- [swagger](https://github.com/swagger-api/swagger-ui) - Swagger UI is a collection of HTML, JavaScript, and CSS assets that dynamically generate beautiful documentation from a Swagger-compliant API.

[↑ Back to top](#table-of-contents)

## Databases

- [arangodb](https://github.com/arangodb/arangodb) - ArangoDB is a native multi-model database with flexible data models for documents, graphs, and key-values. Build high performance applications using a convenient SQL-like query language or JavaScript extensions.
- [beringei](https://github.com/facebookarchive/beringei) - Beringei is a high performance, in-memory storage engine for time series data.
- [cockroachdb](https://github.com/cockroachdb/cockroach/) - CockroachDB - the open source, cloud-native SQL database.
- [couchdb](https://github.com/apache/couchdb) - Apache CouchDB is one of a new breed of database management systems.
- [databend](https://github.com/datafuselabs/databend) - An elastic and reliable Serverless Data Warehouse, offers Blazing Fast Query and combines Elasticity, Simplicity, Low cost of the Cloud, built to make the Data Cloud easy.
- [etcd](https://github.com/etcd-io/etcd) - Distributed reliable key-value store for the most critical data of a distributed system.
- [influxdb](https://github.com/influxdata/influxdb) - Scalable datastore for metrics, events, and real-time analytics.
- [kubeblocks](https://github.com/apecloud/kubeblocks) - KubeBlocks is an open source system software that runs and manages data infrastructure on K8s. It helps developers, SREs, and platform engineers deploy and maintain dedicated DBPaaS, and supports a variety of public clouds and on-premise environments.
- [kubedb](https://github.com/k8sdb/cli) - KubeDB CLI to manage kubernetes ready production-grade Databases.
- [kubesql](https://github.com/xuxinkun/kubesql) - A tool using sql to query the resources of kubernetes, such as pod, node and so on.
- [kvrocks](https://github.com/KvrocksLabs/kvrocks) - Kvrocks is a distributed key value NoSQL database based on RocksDB and compatible with Redis protocol.
- [leveldb](https://github.com/google/leveldb) - LevelDB is a fast key-value storage library written at Google that provides an ordered mapping from string keys to string values.
- [libredb-studio](https://github.com/libredb/libredb-studio) - A web-based SQL IDE that runs next to your data in Kubernetes, with an official Helm chart and an OLM operator, covering PostgreSQL, MySQL, MongoDB, Redis, ClickHouse and other engines.
- [m3](https://github.com/m3db/m3) - M3 monorepo - Distributed TSDB, Aggregator and Query Engine, Prometheus Sidecar, Graphite Compatible, Metrics Platform.
- [mehdb](https://github.com/mhausenblas/mehdb) - Educational Kubernetes-native NoSQL datastore using StatefulSet and persistent volumes.
- [milvus](https://github.com/milvus-io/milvus) - Vector database for scalable similarity search and AI applications.
- [mongodb](https://github.com/mongodb/mongo) - MongoDB is an open source database that uses a document-oriented data model.
- [montydb](https://github.com/davidlatwe/montydb) - Monty, Mongo tinified. MongoDB implemented in Python.
- [nebula](https://github.com/vesoft-inc/nebula) - A distributed, fast open-source graph database featuring horizontal scalability and high availability.
- [nocodb](https://github.com/nocodb/nocodb) - The Open Source Airtable alternative.
- [oceanbase](https://github.com/oceanbase/oceanbase) - A distributed, banking suitable, open-source related database featuring high scalability and high compatibility.
- [opentsdb](https://github.com/OpenTSDB/opentsdb) - A scalable, distributed Time Series Database.
- [polardb-for-postgresql](https://github.com/alibaba/PolarDB-for-PostgreSQL) - PolarDB for PostgreSQL (PolarDB for short) is an open source database system based on PostgreSQL.
- [promscale](https://github.com/timescale/promscale) - Unified observability backend for metrics and traces powered by SQL and built on PostgreSQL and TimescaleDB.
- [redis](https://github.com/redis/redis) - Redis is an in-memory database that persists on disk. The data model is key-value, but many different kind of values are supported: Strings, Lists, Sets, Sorted Sets, Hashes, HyperLogLogs, Bitmaps.
- [rethinkdb](https://github.com/rethinkdb/rethinkdb) - The open-source database for the realtime web.
- [sharding-sphere](https://github.com/apache/shardingsphere) - Distributed database middleware.
- [spicedb](https://github.com/authzed/spicedb) - Inspired by Google's Zanzibar paper, SpiceDB is a database system for managing security-critical application permissions.
- [stolon](https://github.com/sorintlab/stolon) - PostgreSQL cloud native High Availability and more.
- [tidb](https://github.com/pingcap/tidb) - TiDB is a distributed NewSQL database compatible with MySQL protocol.
- [tikv](https://github.com/tikv/tikv) - Distributed transactional key-value database, originally created to complement TiDB.
- [timescaledb](https://github.com/timescale/timescaledb) - An open-source time-series SQL database optimized for fast ingest and complex queries. Packaged as a PostgreSQL extension.
- [tinydb](https://github.com/msiemens/tinydb) - TinyDB is a lightweight document oriented database optimized for your happiness.
- [xline](https://github.com/xline-kv/Xline) - A geo-distributed KV store for metadata management.

[↑ Back to top](#table-of-contents)

## Storage & Data Management

- [awesome-object-storage](https://github.com/mixpeek/awesome-object-storage) - Curated comparison of 21 S3-compatible object storage providers with pricing, gotchas, and tools.
- [cagnard](https://github.com/k3rnL/cagnard) - Self-hosted storage browser for Unix filesystems and S3-compatible object storage with Docker and Kubernetes deployment support.
- [ceph](https://github.com/ceph/ceph) - Ceph is a distributed object, block, and file storage platform.
- [chubaofs](https://github.com/chubaofs/chubaofs) - A distributed storage system for cloud native applications.
- [convoy](https://github.com/rancher/convoy) - A Docker volume plugin, managing persistent container volumes.
- [curve](https://github.com/opencurve/curve) - Curve is a better-used cloud-native SDS storage system, featured with high performance, easy operation, cloud native. Curve is composed with CurveBS and CurveFS based on Raft.
- [enroute](https://github.com/enroute-sh/enroute) - Extremely scalable Git infrastructure that stores repositories in S3-compatible object storage, with stateless compute nodes, a gRPC API and hooks.
- [fastdfs](https://github.com/happyfish100/fastdfs) - FastDFS is an open source high performance distributed file system (DFS). It's major functions include: file storing, file syncing and file accessing, and design for high capacity and load balance.
- [flocker](https://github.com/ClusterHQ/flocker) - Container data volume manager for your Dockerized application.
- [glusterd2](https://github.com/gluster/glusterd2) - GlusterD-2.0 is the distributed management framework to be used for GlusterFS-4.0.
- [glusterfs](https://github.com/gluster/glusterfs) - Gluster is a software defined distributed storage that can scale to several petabytes. It provides interfaces for object, block and file storage.
- [harbor](https://github.com/goharbor/harbor) - An open source trusted cloud native registry project that stores, signs, and scans content.
- [heketi](https://github.com/heketi/heketi) - RESTful based volume management framework for GlusterFS.
- [hwameistor](https://github.com/hwameistor/hwameistor) - Hwameistor is an HA local storage system for cloud-native stateful workloads.
- [infinit](https://github.com/infinit/infinit) - The Infinit policy-based software-defined storage platform.
- [juicefs](https://github.com/juicedata/juicefs) - A distributed POSIX file system built on top of Redis and S3.
- [k8ssandra](https://github.com/k8ssandra/k8ssandra) - K8ssandra is a collection of Helm charts for running Apache Cassandra on Kubernetes in production.
- [kubefs](https://github.com/configurator/kubefs) - Mount kubernetes metadata storage as a filesystem.
- [leofs](https://github.com/leo-project/leofs) - The LeoFS Storage System.
- [longhorn](https://github.com/longhorn/longhorn) - We put storage on cows and move them around from rancher.
- [minio](https://github.com/minio/minio) - Minio is an open source object storage server compatible with Amazon S3 APIs.
- [openebs](https://github.com/openebs/openebs) - OpenEBS is containerized block storage written in Go for cloud native and other environments w/ per container (or pod) QoS SLAs, tiering and replica policies across AZs and environments, and predictable and scalable performance.
- [oras](https://github.com/oras-project/oras) - OCI registry client, managing content like artifacts, images, packages.
- [rook](https://github.com/rook/rook) - File, Block, and Object Storage Services for your Cloud-Native Environment.
- [s3-orchestrator](https://github.com/afreidah/s3-orchestrator) - Storage orchestration layer that places, replicates and moves data across S3-compatible providers behind one S3 endpoint, with read failover, per-provider quotas, compression and encryption.
- [torus](https://github.com/coreos/torus) - Torus Distributed Storage.
- [vitess](https://github.com/vitessio/vitess) - Vitess is a database clustering system for horizontal scaling of MySQL.
- [zenko](https://github.com/scality/Zenko) - Because everyone should be in control of their data.
- [zot](https://github.com/project-zot/zot) - A production-ready vendor-neutral OCI-native container image registry (purely based on OCI Distribution Specification).

[↑ Back to top](#table-of-contents)

## Streaming & Messaging

- [automq](https://github.com/AutoMQ/automq) - A cloud native implementation for Apache Kafka, reducing your cloud infrastructure bill by up to 90%.
- [emqx](https://github.com/emqx/emqx) - EMQ X Broker - Scalable Distributed MQTT Message Broker for IoT in 5G Era.
- [eventmesh](https://github.com/WeBankFinTech/EventMesh) - EventMesh is a dynamic cloud-native eventing infrastructure used to decouple the application and backend middleware layer, which supports a wide range of use cases that encompass complex multi-cloud, widely distributed topologies using diverse technology stacks.
- [flume](https://github.com/apache/flume) - Apache Flume is a distributed, reliable, and available service for efficiently collecting, aggregating, and moving large amounts of log data.
- [gnatsd](https://github.com/nats-io/nats-server) - High-Performance server for NATS, the cloud native messaging system.
- [jocko](https://github.com/travisjeffery/jocko) - Kafka implemented in Golang with built-in coordination (No ZK dep, single binary install, Cloud Native).
- [kafka](https://github.com/apache/kafka) - A distributed streaming platform.
- [kubemq](https://github.com/kubemq-io/kubemq) - KubeMQ is Enterprise-grade message broker native for Docker and Kubernetes.
- [nsq](https://github.com/nsqio/nsq) - A realtime distributed messaging platform.
- [outpost](https://github.com/hookdeck/outpost) - Open-source outbound webhooks and event destinations infrastructure for delivering events from cloud-native services to user-defined destinations.
- [pulsar](https://github.com/apache/pulsar) - A distributed messaging and streaming platform.
- [rabbitmq](https://github.com/rabbitmq) - RabbitMQ is the most widely deployed open source message broker.
- [rocketmq](https://github.com/apache/rocketmq) - Apache RocketMQ is a distributed messaging and streaming platform with low latency, high performance and reliability, trillion-level capacity and flexible scalability.

[↑ Back to top](#table-of-contents)

## Service Mesh

- [aeraki](https://github.com/aeraki-framework/aeraki) - Manage any layer 7 traffic in an Istio service mesh.
- [amalgam8](https://github.com/amalgam8/amalgam8) - Content and Version-based Routing Fabric for Polyglot Microservices.
- [consul](https://github.com/hashicorp/consul) - Consul is a distributed, highly available, and data center aware solution to connect and configure applications across dynamic, distributed infrastructure.
- [easemesh](https://github.com/megaease/easemesh) - A service mesh implementation for connecting, control, and observe services in spring-cloud.
- [getmesh](https://github.com/tetratelabs/getmesh) - An integration, and lifecycle management CLI tool that ensures the use of supported and trusted versions of Istio.
- [istio](https://github.com/istio/istio) - Connect, secure, control, and observe services.
- [kmesh](https://github.com/kmesh-net/kmesh) - High Performance Service Mesh Data Plane Based on Programmable Kernel.
- [kuma](https://github.com/kumahq/kuma) - Universal Control Plane for your Service Mesh.
- [linkerd](https://github.com/linkerd/linkerd) - Resilient service mesh for cloud native apps.
- [linkerd2](https://github.com/linkerd/linkerd2) - Ultralight, security-first service mesh for Kubernetes. Main repo for Linkerd 2.x.
- [maesh](https://github.com/containous/maesh) - Simpler Service Mesh.
- [merbridge](https://github.com/merbridge/merbridge) - Use eBPF to speed up your Service Mesh like crossing an Einstein-Rosen Bridge.
- [nginmesh](https://github.com/nginxinc/nginmesh) - Service Mesh using Nginx.
- [nginx-unit](https://github.com/nginx/unit) - NGINX Unit is a new, lightweight, open source application server built to meet the demands of dynamic and distributed applications.
- [opensergo-specification](https://github.com/opensergo/opensergo-specification) - OpenSergo is an open, language-agnostic cloud-native service governance specification.
- [osm](https://github.com/openservicemesh/osm) - Open Service Mesh (OSM) is a lightweight, extensible, cloud native service mesh that allows users to uniformly manage, secure, and get out-of-the-box observability features for highly dynamic microservice environments.
- [secretscanner](https://github.com/deepfence/SecretScanner) - Find secrets and passwords in container images and file systems.
- [sermant](https://github.com/sermant-io/Sermant) - A Cloud-Native Proxyless Service Mesh based on Java Bytecode Enhancement Technology.
- [servicecomb](https://github.com/ServiceComb) - ServiceComb is a microservice framework that provides an easy way to develop and deploy applications in the cloud.
- [slime](https://github.com/slime-io/slime) - Slime is a CRD controller for istio.

[↑ Back to top](#table-of-contents)

## Service Discovery & Registry

- [admiral](https://github.com/istio-ecosystem/admiral) - Admiral provides automatic configuration generation, syncing and service discovery for multicluster Istio service mesh.
- [apollo](https://github.com/ctripcorp/apollo) - Apollo is a reliable configuration management system suitable for microservice configuration management scenarios.
- [clusterpedia](https://github.com/clusterpedia-io/clusterpedia) - Clusterpedia is used for complex resource searches across multiple clusters, support simultaneous search of a single kind of resource or multiple kinds of resources existing in multiple clusters.
- [confd](https://github.com/kelseyhightower/confd) - Manage local application configuration files using templates and data from etcd or consul.
- [coredns](https://github.com/coredns/coredns) - CoreDNS is a DNS server that chains middleware.
- [eureka](https://github.com/Netflix/eureka) - AWS Service registry for resilient mid-tier load balancing and failover.
- [kosmos](https://github.com/kosmos-io/kosmos) - The limitless expansion of Kubernetes. Make Kubernetes without boundaries.
- [open-service-broker-sdk](https://github.com/openshift/open-service-broker-sdk) - A starting point for creating service brokers implementing the Open Service Broker API.
- [polaris](https://github.com/polarismesh/polaris) - Service discovery and governance center for distributed and microservice architecture.
- [registrator](https://github.com/gliderlabs/registrator) - Service registry bridge for Docker with pluggable adapters.
- [rotor](https://github.com/turbinelabs/rotor) - Rotor is a fast, lightweight bridge between your service discovery and the configuration APIs of Envoy. Rotor supports Kubernetes, Consul, AWS (EC2 and ECS), DC/OS, flat files, and even other EDS/CDS implementations.
- [service-broker](https://github.com/openservicebrokerapi/servicebroker) - Open Service Broker API Specification.
- [service-catalog](https://github.com/kubernetes-sigs/service-catalog) - Consume services in Kubernetes using the Open Service Broker API.
- [skydns](https://github.com/skynetservices/skydns1) - DNS for skynet or any other service discovery.
- [steward](https://github.com/deis/steward) - The Kubernetes-native Service Broker.
- [synapse](https://github.com/airbnb/synapse) - A transparent service discovery framework for connecting an SOA.
- [vulcand](https://github.com/vulcand/vulcand) - Programmatic load balancer backed by Etcd.
- [zookeeper](https://github.com/apache/zookeeper) - Apache ZooKeeper is an effort to develop and maintain an open-source server which enables highly reliable distributed coordination.

[↑ Back to top](#table-of-contents)

## Networking & Connectivity

- [antrea](https://github.com/antrea-io/antrea) - Antrea is a Kubernetes networking based on Open vSwitch.
- [bumblebee](https://github.com/solo-io/bumblebee) - Get eBPF programs running from the cloud to the kernel in 1 line of bash.
- [calico](https://github.com/projectcalico) - Cloud native networking and network security.
- [cilium](https://github.com/cilium/cilium) - API-aware Networking and Security using eBPF and XDP.
- [cni](https://github.com/containernetworking/cni) - Container Network Interface - networking for Linux containers.
- [cni-genie](https://github.com/cni-genie/CNI-Genie) - CNI-Genie for choosing pod network of your choice during deployment time. Supported pod networks - Calico, Flannel, Romana, Weave.
- [contiv](https://github.com/contiv) - Container networking for various use cases.
- [flannel](https://github.com/coreos/flannel) - Flannel is a network fabric for containers, designed for Kubernetes.
- [hubble](https://github.com/cilium/hubble) - Hubble - Network, Service & Security Observability for Kubernetes.
- [istio-cni](https://github.com/istio/cni) - Istio CNI to setup kubernetes pod namespaces to redirect traffic to sidecar proxy.
- [knitter](https://github.com/ZTE/Knitter) - Kubernetes network solution.
- [kube-ovn](https://github.com/alauda/kube-ovn) - Kube-OVN, a Kubernetes network fabric for enterprises that is rich in functions and easy in operations.
- [kube-router](https://github.com/cloudnativelabs/kube-router) - Kube-router, a turnkey solution for Kubernetes networking.
- [kubecdn](https://github.com/ilhaan/kubeCDN) - Self-hosted CDN based on Kubernetes.
- [kubeslice](https://github.com/kubeslice/kubeslice) - KubeSlice enables Kubernetes pods and services to communicate seamlessly across clusters, clouds, edges, and data centers by creating logical application boundaries known as Slices.
- [matchbox](https://github.com/poseidon/matchbox) - Network boot and provision Container Linux clusters (e.g. etcd3, Kubernetes, more).
- [multus](https://github.com/k8snetworkplumbingwg/multus-cni) - A CNI meta-plugin for multi-homed pods in Kubernetes.
- [pingora](https://github.com/cloudflare/pingora) - A library for building fast, reliable and evolvable network services.
- [spiderpool](https://github.com/spidernet-io/spiderpool) - Underlay and RDMA network solution of the Kubernetes, for bare metal, VM and any public cloud.
- [submariner](https://github.com/submariner-io/submariner) - Connect all your Kubernetes clusters, no matter where they are in the world.
- [weave](https://github.com/weaveworks/weave) - Simple, resilient multi-host Docker networking and more.
- [ziti](https://github.com/openziti/ziti) - The parent project for OpenZiti. Here you will find the executables for a fully zero trust, application embedded, programmable network.

[↑ Back to top](#table-of-contents)

## Load Balancing & Ingress

- [apisix-ingress-controller](https://github.com/apache/apisix-ingress-controller) - Ingress controller for K8s.
- [bunkerweb](https://github.com/bunkerity/bunkerweb) - Open-source Web Application Firewall and reverse proxy with Kubernetes integration.
- [caddy](https://github.com/caddyserver/caddy) - Fast, cross-platform HTTP/2 web server with automatic HTTPS.
- [cloudflared](https://github.com/cloudflare/cloudflared) - Cloudflare Tunnel client (formerly Argo Tunnel).
- [contour](https://github.com/projectcontour/contour) - Contour is a Kubernetes ingress controller for Lyft's Envoy proxy.
- [dev-proxy](https://github.com/microsoft/dev-proxy) - Dev Proxy is a command line tool that simulates real world behaviors of HTTP APIs, including Microsoft Graph, locally.
- [envoy](https://github.com/envoyproxy/envoy) - C++ front/service proxy.
- [func-e](https://github.com/tetratelabs/func-e) - func-e (pronounced funky) makes running Envoy easy.
- [gimbal](https://github.com/projectcontour/gimbal) - Heptio Gimbal is an ingress load balancing platform capable of routing traffic to multiple Kubernetes and OpenStack clusters. Built by Heptio in partnership with Actapio.
- [gobetween](https://github.com/yyyar/gobetween) - Modern & minimalistic load balancer for the Cloud era.
- [haproxy](https://github.com/haproxy/haproxy) - HAProxy is a free, very fast and reliable solution offering high availability, load balancing, and proxying for TCP and HTTP-based applications.
- [inlets-operator](https://github.com/inlets/inlets-operator) - Add public LoadBalancers to your local Kubernetes clusters.
- [katran](https://github.com/facebookincubator/katran) - A high performance layer 4 load balancer.
- [kedge](https://github.com/improbable-eng/kedge) - kEdge - Kubernetes Edge Proxy for gRPC and HTTP Microservices.
- [kong-ingress](https://github.com/koli/kong-ingress) - A Kubernetes Ingress for Kong.
- [kubernetes-ingress-controller](https://github.com/Kong/kubernetes-ingress-controller) - Deploy Kong in a native Kubernetes Ingress Controller.
- [loxilb](https://github.com/loxilb-io/loxilb) - eBPF powered cloud-native load-balancer providing efficient externalLB, clusterIP and nodePort services for Kubernetes.
- [metallb](https://github.com/metallb/metallb) - A network load-balancer implementation for Kubernetes using standard routing protocols.
- [mosn](https://github.com/mosn/mosn) - MOSN is a cloud native proxy for edge or service mesh.
- [nginx](https://github.com/nginx/nginx) - Nginx is an HTTP and reverse proxy server, a mail proxy server, and a generic TCP/UDP proxy server, originally written by Igor Sysoev.
- [nginx-kubernetes-ingress](https://github.com/nginxinc/kubernetes-ingress) - NGINX and NGINX Plus Ingress Controllers for Kubernetes.
- [reverse-proxy](https://github.com/microsoft/reverse-proxy) - A toolkit for developing high-performance HTTP reverse proxy applications.
- [ribbon](https://github.com/Netflix/ribbon) - Ribbon is a Inter Process Communication (remote procedure calls) library with built in software load balancers. The primary usage model involves REST calls with various serialization scheme support.
- [skipper](https://github.com/zalando/skipper) - An HTTP router and reverse proxy for service composition, including use cases like Kubernetes Ingress.
- [traefik](https://github.com/containous/traefik) - Træfik, a modern reverse proxy.
- [voyager](https://github.com/voyagermesh/voyager) - Secure Ingress Controller for Kubernetes.

[↑ Back to top](#table-of-contents)

## RPC Frameworks

- [brpc](https://github.com/apache/incubator-brpc) - Most common RPC framework used throughout Baidu, with 600,000+ instances and 500+ kinds of services, called "baidu-rpc" inside Baidu.
- [drpc](https://github.com/storj/drpc) - drpc is a lightweight, drop-in replacement for gRPC.
- [finagle](https://github.com/twitter/finagle) - A fault tolerant, protocol-agnostic RPC system.
- [grpc](https://github.com/grpc) - A high performance, open source, general-purpose RPC framework.
- [kitex](https://github.com/cloudwego/kitex) - A high-performance and strong-extensibility Golang RPC framework that helps developers build microservices.
- [proxygen](https://github.com/facebook/proxygen) - A collection of C++ HTTP libraries including an easy to use HTTP server.
- [rsocket](https://github.com/rsocket) - Streaming message protocol with Reactive Extension/Stream semantics.
- [sofa-bolt](https://github.com/sofastack/sofa-bolt) - SOFABolt is a lightweight, easy to use and high performance remoting framework based on Netty.
- [sofa-rpc](https://github.com/sofastack/sofa-rpc) - SOFARPC is a high-performance, high-extensibility, production-level Java RPC framework.
- [tars](https://github.com/TarsCloud/Tars) - Tars is a high-performance RPC framework based on name service and Tars protocol, also integrated administration platform, and implemented hosting-service via flexible schedule.
- [thrift](https://github.com/apache/thrift) - Apache thrift.

[↑ Back to top](#table-of-contents)

## Runtimes & Platforms

- [agones](https://github.com/googleforgames/agones) - Dedicated Game Server Hosting and Scaling for Multiplayer Games on Kubernetes.
- [cloud-in-a-bottle](https://github.com/cloud-in-a-bottle/cloud-in-a-bottle) - Self-hosted platform that builds Git-sourced apps into rootless Podman containers, each with its own subdomain and optional TCP/UDP ports.
- [containerd](https://github.com/containerd/containerd) - An open and reliable container runtime.
- [containerd-wasm-shims](https://github.com/deislabs/containerd-wasm-shims) - Containerd shims for running WebAssembly workloads in Kubernetes.
- [cri-o](https://github.com/cri-o/cri-o) - Open Container Initiative-based implementation of Kubernetes Container Runtime Interface.
- [crun](https://github.com/containers/crun) - A fast and lightweight fully featured OCI runtime and C library for running containers.
- [firecracker-containerd](https://github.com/firecracker-microvm/firecracker-containerd) - firecracker-containerd enables containerd to manage containers as Firecracker microVMs.
- [forge](https://github.com/reliant-labs/forge) - Go and React framework and CLI that generates Connect RPC services from protobuf and SQL migrations and deploys them to Kubernetes, Docker Compose or host processes.
- [frakti](https://github.com/kubernetes/frakti) - The hypervisor-based container runtime for Kubernetes.
- [gvisor](https://github.com/google/gvisor) - Sandboxed Container Runtime.
- [hyperd](https://github.com/hyperhq/hyperd) - HyperContainer Daemon.
- [img](https://github.com/genuinetools/img) - Standalone, daemon-less, unprivileged Dockerfile and OCI compatible container image builder.
- [jokku](https://github.com/wes/jokku) - Self-hosted PaaS with Dokku's git push workflow that runs each app instance in a Firecracker microVM across a cluster.
- [katacontainers](https://katacontainers.io/) - Kata Containers is a new open source project building extremely lightweight virtual machines that seamlessly plug into the containers ecosystem.
- [krustlet](https://github.com/deislabs/krustlet) - Kubernetes Rust Kubelet.
- [kuasar](https://github.com/kuasar-io/kuasar) - An efficient container runtime that provides cloud-native, all-scenario multiple sandbox container solutions.
- [kubernetes-lts](https://github.com/klts-io/kubernetes-lts) - Kubernetes LTS(long term support).
- [levelrail](https://github.com/glincker/levelrail) - Lightweight self-hosted PaaS in one Go binary that deploys apps and databases to your own servers, with git push deploys, HTTPS, preview environments and rollbacks.
- [lima](https://github.com/AkihiroSuda/lima) - Linux virtual machines, on macOS (aka "Linux-on-Mac", "macOS subsystem for Linux", "containerd for Mac", unofficially).
- [moby](https://github.com/moby/moby) - Moby Project - a collaborative project for the container ecosystem to assemble container-based systems.
- [mocker](https://github.com/us/mocker) - Docker-compatible container CLI for macOS, built on Apple's Containerization framework.
- [openriti](https://github.com/openchoreo/openchoreo) (formerly OpenChoreo) - an open-source internal developer platform to run your apps, infrastructure resources and AI agents on Kubernetes.
- [podman](https://github.com/containers/podman) - A tool for managing OCI containers and pods.
- [pouch](https://github.com/alibaba/pouch) - Pouch is an open-source project created to promote the container technology movement.
- [railcar](https://github.com/oracle/railcar) - RailCar: Rust implementation of the Open Containers Initiative oci-runtime.
- [rkt](https://github.com/rkt/rkt) - Rkt is a pod-native container engine for Linux. It is composable, secure, and built on standards.
- [runwasi](https://github.com/containerd/runwasi) - Facilitates running Wasm/WASI workloads managed by containerd.
- [spin](https://github.com/fermyon/spin) - Spin is an open source framework for building and running fast, secure, and composable cloud microservices with WebAssembly.
- [virtlet](https://github.com/Mirantis/virtlet) - Kubernetes CRI implementation for running VM workloads.
- [wasm-micro-runtime](https://github.com/bytecodealliance/wasm-micro-runtime) - WebAssembly Micro Runtime (WAMR).
- [wasmcloud](https://github.com/wasmCloud/wasmCloud) - wasmCloud is a universal host runtime for actors built with WebAssembly and capability providers.
- [wazero](https://github.com/tetratelabs/wazero) - The zero dependency WebAssembly runtime for Go developers.

[↑ Back to top](#table-of-contents)

## Workload Orchestration & Scheduling

- [alameda](https://github.com/containers-ai/alameda) - Intelligent Resources Orchestrator for Kubernetes by using machine learning.
- [blox](https://github.com/blox/blox) - Open source tools for building custom schedulers on Amazon ECS.
- [cluster-autoscaler](https://github.com/kubernetes/autoscaler) - Kubernetes Cluster Autoscaler for dynamic node scaling across cloud providers.
- [compose](https://github.com/docker/compose) - Define and run multi-container applications with Docker.
- [conductor](https://github.com/Netflix/conductor) - Conductor is a microservices orchestration engine.
- [dcos](https://github.com/dcos) - Datacenter Operating System.
- [deis](https://github.com/deis/deis) - Deis v1, the CoreOS and Docker PaaS: Your PaaS. Your Rules.
- [descheduler](https://github.com/kubernetes-sigs/descheduler) - Descheduler for Kubernetes.
- [eks-distro](https://github.com/aws/eks-distro) - Amazon EKS Distro (EKS-D) is a Kubernetes distribution based on and used by Amazon Elastic Kubernetes Service (EKS) to create reliable and secure Kubernetes clusters.
- [fleet](https://github.com/coreos/fleet) - Fleet ties together systemd and etcd into a distributed init system.
- [hami](https://github.com/Project-HAMi/HAMi) - Heterogeneous GPU Sharing on Kubernetes.
- [karmada](https://github.com/karmada-io/karmada) - Open, Multi-Cloud, Multi-Cluster Kubernetes Orchestration.
- [kcp](https://github.com/kcp-dev/kcp) - Multi-tenant control plane for running many virtual Kubernetes clusters.
- [koordinator](https://github.com/koordinator-sh/koordinator) - QoS based scheduling system for hybrid orchestration workloads on Kubernetes, bringing workloads the best layout and status.
- [kruise](https://github.com/openkruise/kruise) - Automate application workloads management on Kubernetes.
- [kubeadmiral](https://github.com/kubewharf/kubeadmiral) - Multi-cluster Kubernetes Orchestration.
- [kubernetes](https://github.com/kubernetes/kubernetes) - Production-Grade Container Scheduling and Management.
- [kueue](https://github.com/kubernetes-sigs/kueue) - Kubernetes-native Job Queueing.
- [marathon](https://github.com/mesosphere/marathon) - Deploy and manage containers (including Docker) on top of Apache Mesos at scale.
- [mesos](https://github.com/apache/mesos) - Apache Mesos abstracts CPU, memory, storage, and other compute resources away from machines (physical or virtual), enabling fault-tolerant and elastic distributed systems to easily be built and run effectively.
- [ocm](https://github.com/open-cluster-management-io/OCM) - The open-cluster-management.io project is focused on enabling end-to-end visibility and control across your Kubernetes clusters.
- [peon](https://github.com/Peon-sh/Peon) - Open-source self-hosted Docker PaaS for deploying Git apps, Compose stacks, databases, and static sites to your own servers.
- [serf](https://github.com/hashicorp/serf) - Service orchestration and management tool by hashicorp.
- [service-fabric](https://github.com/Microsoft/service-fabric) - Service Fabric is a distributed systems platform for packaging, deploying, and managing stateless and stateful distributed applications and containers at large scale.
- [swan](https://github.com/Dataman-Cloud/swan) - A Distributed, Highly Available Mesos Scheduler, Inspired by the design of Google Borg.
- [swarm](https://github.com/docker/classicswarm) - Swarm: a Docker-native clustering system.
- [vamp](https://github.com/magneticio/vamp) - Vamp - canary releasing and autoscaling for microservice systems.
- [volcano](https://github.com/volcano-sh/volcano) - A Kubernetes Native Batch System (Project under CNCF).

[↑ Back to top](#table-of-contents)

## Serverless Platforms

- [booster](https://github.com/boostercloud/booster) - Booster is a framework for building and deploying reliable and scalable event-driven serverless applications.
- [dapr](https://github.com/dapr/dapr) - Dapr is a portable, event-driven, runtime for building distributed applications across cloud and edge.
- [dispatch](https://github.com/vmware/dispatch) - Dispatch is a framework for deploying and managing serverless style applications.
- [easyfaas](https://github.com/baidu/EasyFaaS) - EasyFaaS is a stateless, high-performance function compute service engine with light dependencies, strong adaptability, and low resource usage.
- [eventing](https://github.com/knative/eventing) - Open source specification and implementation of Knative event binding and delivery.
- [faas-netes](https://github.com/openfaas/faas-netes) - Enable Kubernetes as a backend for Functions as a Service (OpenFaaS).
- [firecamp](https://github.com/cloudstax/firecamp) - Serverless Platform for the stateful services.
- [firecracker](https://github.com/firecracker-microvm/firecracker) - Secure and fast microVMs for serverless computing.
- [fission](https://github.com/fission/fission) - Fast Serverless Functions for Kubernetes.
- [fn](https://github.com/fnproject/fn) - The container native, cloud agnostic serverless platform.
- [funktion](https://github.com/funktionio/funktion/) - A CLI tool for working with funktion.
- [fx](https://github.com/metrue/fx) - Poor man's serverless framework based on Docker, Function as a Service with painless.
- [ironfunctions](https://github.com/iron-io/functions) - IronFunctions - the serverless microservices platform.
- [keda](https://github.com/kedacore/keda) - KEDA is a Kubernetes-based Event Driven Autoscaling component. It provides event driven scale for any container running in Kubernetes.
- [knative-lambda-runtime](https://github.com/triggermesh/knative-lambda-runtime) - Running AWS Lambda Functions on Knative/Kubernetes Clusters.
- [knix](https://github.com/knix-microfunctions/knix) - KNIX MicroFunctions is a serverless computing platform that combines container-based resource isolation with a lightweight execution model using processes to significantly improve resource efficiency and decrease the function startup latency. KNIX MicroFunctions works in Knative as well as bare metal or virtual machine-based environments.
- [kubeless](https://github.com/kubeless/kubeless) - Kubernetes Native Serverless Framework.
- [laf](https://github.com/labring/laf) - Laf is a cloud development platform offering ready-to-use resources like cloud functions, databases, and storage. It empowers developers to quickly unleash their creativity.
- [layotto](https://github.com/mosn/layotto) - A fast and efficient cloud native application runtime.
- [nuclio](https://github.com/nuclio/nuclio) - High-Performance Serverless event and data processing platform.
- [openfaas](https://github.com/openfaas/faas) - OpenFaaS - Serverless Functions Made Simple for Docker & Kubernetes.
- [openfunction](https://github.com/OpenFunction/OpenFunction) - Cloud Native Function-as-a-Service Platform.
- [openwhisk](http://openwhisk.apache.org/) - Apache OpenWhisk (Incubating) is a serverless, open source cloud platform that executes functions in response to events at any scale.
- [osiris](https://github.com/deislabs/osiris) - A general purpose, scale-to-zero component for Kubernetes.
- [riff](https://github.com/projectriff/riff) - Riff is for functions.
- [serverless](https://github.com/serverless/serverless) - Serverless Framework – Build web, mobile and IoT applications with serverless architectures using AWS Lambda, Azure Functions, Google CloudFunctions & more!
- [serverless-devs](https://github.com/Serverless-Devs/Serverless-Devs)  - Serverless Devs developer tool.
- [serving](https://github.com/knative/serving) - Kubernetes-based, scale-to-zero, request-driven compute.
- [spec](https://github.com/cloudevents/spec) - CloudEvents Specification.
- [sqoop](https://github.com/solo-io/sqoop) - The GraphQL Engine powered by Gloo.
- [tau](https://github.com/taubyte/tau) - Easily build Cloud Computing Platforms with features like Serverless WebAssembly Functions, Frontend Hosting, Object Storage, K/V Database, and Pub-Sub Messaging.
- [thanos](https://github.com/thanos-io/thanos) - Highly available Prometheus setup with long term storage capabilities.

[↑ Back to top](#table-of-contents)

## Kubernetes Operators

- [agenttier](https://github.com/agenttier/agenttier) - Kubernetes-native operator that manages isolated, persistent sandboxes for human developers and AI agents through Sandbox CRDs, with built-in governance, warm-pod pool, and a streaming agent-mode REST API.
- [bank-vaults](https://github.com/banzaicloud/bank-vaults) - A Vault swiss-army knife: a K8s operator, Go client with automatic token renewal, automatic configuration, multiple unseal options and more. A CLI tool to init, unseal and configure Vault (auth methods, secret engines). Direct secret injection into Pods.
- [clickhouse-operator](https://github.com/ClickHouse/clickhouse-operator) - The official Kubernetes operator for ClickHouse that deploys and manages ClickHouse and ClickHouse Keeper clusters.
- [eunomia](https://github.com/KohlsTechnology/eunomia) - A GitOps Operator for Kubernetes.
- [fabedge](https://github.com/FabEdge/fabedge) - Secure Edge Networking Based On Kubernetes And KubeEdge.
- [gateway-operator](https://github.com/kong/gateway-operator) - Kong Gateway Operator is a Kubernetes Operator that can manage your Kong Ingress Controller, Kong Gateway Data Planes, or both together when running on Kubernetes.
- [jupyter-notebook-validator-operator](https://github.com/tosin2013/jupyter-notebook-validator-operator) - Validates Jupyter notebooks on Kubernetes/OpenShift (Papermill, golden outputs, Git, model validation).
- [k0smotron](https://github.com/k0sproject/k0smotron) - k0smotron is a powerful open-source tool for the efficient management of k0s Kubernetes clusters.
- [kaito](https://github.com/Azure/kaito) - Kubernetes AI Toolchain Operator.
- [keel](https://github.com/keel-hq/keel) - Kubernetes Operator to automate Helm, DaemonSet, StatefulSet & Deployment updates.
- [kopf](https://github.com/nolar/kopf) - A Python framework to write Kubernetes operators in just few lines of code.
- [kube-green](https://github.com/kube-green/kube-green) - A Kubernetes operator to reduce CO2 footprint of your clusters.
- [kubebuilder](https://github.com/kubernetes-sigs/kubebuilder) - Kubebuilder - SDK for building Kubernetes APIs using CRDs.
- [kubecarrier](https://github.com/kubermatic/kubecarrier) - KubeCarrier - Service Management at Scale.
- [kubedirector](https://github.com/bluek8s/kubedirector) - Kubernetes Director (aka KubeDirector) for deploying and managing stateful applications on Kubernetes.
- [kubegres](https://github.com/reactive-tech/kubegres) - Kubegres is a Kubernetes operator allowing to deploy one or many clusters of PostgreSql instances and manage databases replication, failover and backup.
- [kubeoperator](https://github.com/KubeOperator/KubeOperator) - KubeOperator is an open source lightweight Kubernetes distribution focused on helping enterprises plan, deploy, and operate production-grade K8s clusters.
- [kubevirt](https://github.com/kubevirt/kubevirt) - Kubernetes Virtualization Operator with API and runtime in order to define and manage virtual machines.
- [kubevirtbmc](https://github.com/kubevirtbmc/kubevirtbmc) - A Kubernetes operator of virtual BMCs that provide Redfish and IPMI services for KubeVirt virtual machines.
- [kudo](https://github.com/kudobuilder/kudo) - Kubernetes Universal Declarative Operator (KUDO).
- [operator-lifecycle-manager](https://github.com/operator-framework/operator-lifecycle-manager) - A management framework for extending Kubernetes with Operators.
- [operator-sdk](https://github.com/operator-framework/operator-sdk) - SDK for building Kubernetes applications. Provides high level APIs, useful abstractions, and project scaffolding.
- [prometheus-operator](https://github.com/coreos/prometheus-operator) - Prometheus Operator creates/configures/manages Prometheus clusters atop Kubernetes.
- [spark-on-k8s-operator](https://github.com/GoogleCloudPlatform/spark-on-k8s-operator) - Kubernetes operator for managing the lifecycle of Apache Spark applications on Kubernetes.
- [strimzi-kafka-operator](https://github.com/strimzi/strimzi-kafka-operator) - Apache Kafka running on Kubernetes.
- [tidb-operator](https://github.com/pingcap/tidb-operator) - TiDB operator creates and manages TiDB clusters running in Kubernetes.
- [vault-secrets-operator](https://github.com/ricoberger/vault-secrets-operator) - Create Kubernetes secrets from Vault for a secure GitOps based workflow.
- [xline-operator](https://github.com/xline-kv/xline-operator) - A powerful tool designed to automate the process of bootstrapping, monitoring, snapshotting, and recovering an xline cluster on Kubernetes.

[↑ Back to top](#table-of-contents)

## Edge & IoT

- [akri](https://github.com/project-akri/akri) - A Kubernetes Resource Interface for the Edge.
- [baetyl](https://github.com/baetyl/baetyl) - Extend cloud computing, data and service seamlessly to edge devices.
- [eliot](https://github.com/ernoaapa/eliot) - Open source system for managing containerized applications in IoT device.
- [iotedge](https://github.com/Azure/iotedge) - The IoT Edge OSS project.
- [k0s](https://github.com/k0sproject/k0s) - Zero Friction Kubernetes.
- [k3s](https://github.com/k3s-io/k3s) - Lightweight Kubernetes.
- [kairos](https://github.com/kairos-io/kairos) - The immutable Linux meta-distribution for edge Kubernetes.
- [kubeedge](https://github.com/kubeedge/kubeedge) - Kubernetes Native Edge Computing Framework (project under CNCF).
- [octopus](https://github.com/cnrancher/octopus) - Lightweight device management system for Kubernetes/k3s.
- [openyurt](https://github.com/openyurtio/openyurt) - Extending your native Kubernetes to edge(project under CNCF).
- [superedge](https://github.com/superedge/superedge) - An edge-native container management system for edge computing.

[↑ Back to top](#table-of-contents)

## Observability & Monitoring

- [cadvisor](https://github.com/google/cadvisor) - Analyzes resource usage and performance characteristics of running containers.
- [cortex](https://github.com/cortexproject/cortex) - A multitenant, horizontally scalable Prometheus as a Service.
- [deepflow](https://github.com/deepflowys/deepflow) - A highly automated observability platform.
- [docker-elk](https://github.com/deviantony/docker-elk) - The ELK stack powered by Docker and Compose.
- [ebpftop](https://github.com/Netflix/bpftop) - bpftop provides a dynamic real-time view of running eBPF programs. It displays the average runtime, events per second, and estimated total CPU % for each program.
- [elasticsearch-hq](https://github.com/ElasticHQ/elasticsearch-HQ) - Monitoring and Management Web Application for ElasticSearch instances and clusters.
- [goldpinger](https://github.com/bloomberg/goldpinger) - Debugging tool for Kubernetes which tests and displays connectivity between nodes in the cluster.
- [grafana](https://github.com/grafana/grafana) - The tool for beautiful monitoring and metric analytics & dashboards for Graphite, InfluxDB & Prometheus & More.
- [hawkular-metrics](https://github.com/hawkular/hawkular-metrics) - Time Series Metrics Engine based on Cassandra.
- [highlight](https://github.com/highlight/highlight) - The open source, full-stack monitoring platform. Error monitoring, session replay, logging and more.
- [inspektor-gadget](https://github.com/inspektor-gadget/inspektor-gadget) - The eBPF tool and systems inspection framework for Kubernetes, containers and Linux hosts.
- [istio-ui](https://github.com/jukylin/istio-ui) - Istio config management backend.
- [kelemetry](https://github.com/kubewharf/kelemetry) - Global control plane tracing for Kubernetes.
- [kepler](https://github.com/sustainable-computing-io/kepler) - Kepler (Kubernetes-based Efficient Power Level Exporter) uses eBPF to probe performance counters and other system stats, use ML models to estimate workload energy consumption based on these stats, and exports them as Prometheus metrics.
- [kiali](https://github.com/kiali/kiali) - Kiali project to help istio service mesh observability.
- [kibana](https://github.com/elastic/kibana) - Kibana analytics and search dashboard for Elasticsearch.
- [kindling](https://github.com/Kindling-project/kindling) - eBPF-based CloudNative Monitor tool.
- [kube-ops-view](https://github.com/hjacobs/kube-ops-view) - Kubernetes Operational View - read-only system dashboard for multiple K8s clusters.
- [kube-state-metrics](https://github.com/kubernetes/kube-state-metrics) - Add-on agent to generate and expose cluster-level metrics.
- [kubenurse](https://github.com/postfinance/kubenurse) - Kubernetes network monitoring.
- [kubernetes-zabbix](https://github.com/monitoringartist/kubernetes-zabbix) - Kubernetes Zabbix/Grafana cluster (bare metal, Google Computer Engine - GCE, Google Container Engine - GKE).
- [kubeshark](https://github.com/kubeshark/kubeshark) - The API traffic viewer for Kubernetes providing deep visibility into all API traffic and payloads going in, out and across containers and pods inside a Kubernetes cluster. Think TCPDump and Wireshark re-invented for Kubernetes.
- [lake](https://github.com/merico-dev/lake) - Data lake for dev.
- [metaflow](https://github.com/metaflowys/metaflow) - MetaFlow is an automated observability platform for cloud-native developers.
- [middleware](https://github.com/middleware-labs/mw-agent) - Full-stack observability platform with SRE agent.
- [monoscope](https://github.com/monoscope-tech/monoscope) - OpenTelemetry-native logs, traces and metrics platform that stores telemetry, including API request and response payloads, in S3-compatible object storage as Delta Lake/Parquet.
- [monosi](https://github.com/monosidev/monosi) - Open source data observability platform.
- [naftis](https://github.com/XiaoMi/naftis) - An excellent dashboard for Istio built with love.
- [nexclipper](https://github.com/NexClipper/NexClipper) - An open source software for monitoring Kubernetes and containers.
- [nightingale](https://github.com/ccfos/nightingale) - Self-hosted alerting for metrics, logs, and databases, with a built-in AI agent and MCP server.
- [octant](https://github.com/vmware-tanzu/octant) - Highly extensible platform for developers to better understand the complexity of Kubernetes clusters.
- [open-falcon](https://github.com/XiaoMi/open-falcon) - Enterprise Internet monitoring system from Xiaomi.
- [opentelemetry-collector](https://github.com/open-telemetry/opentelemetry-collector) - Vendor-neutral telemetry pipelines for metrics, logs, and traces.
- [owl](https://github.com/TalkingData/owl) - Distributed monitoring system from TalkingData.
- [parca](https://github.com/parca-dev/parca) - Continuous profiling for analysis of CPU and memory usage, down to the line number and throughout time. Saving infrastructure cost, improving performance, and increasing reliability.
- [perses](https://github.com/perses/perses) - The CNCF candidate for observability visualisation.
- [pixie](https://github.com/pixie-io/pixie) - Instant Kubernetes-Native Application Observability.
- [prometheus](https://github.com/prometheus/prometheus) - The Prometheus monitoring system and time series database.
- [scope](https://github.com/weaveworks/scope) - Monitoring, visualisation & management for Docker & Kubernetes.
- [searchlight](https://github.com/searchlight/searchlight) - Alerts for Kubernetes.
- [sloop](https://github.com/salesforce/sloop) - Kubernetes History Visualization.
- [sofa-lookout](https://github.com/sofastack/sofa-lookout) - Lookout can help you to measure and monitor the status of the target system with its multi-dimensional metrics.
- [solidping](https://github.com/fclairamb/solidping) - Uptime and synthetic monitoring with status pages, in-cluster private agents and a Helm chart.
- [starship](https://github.com/tricorder-observability/Starship) - Next-generation Observability platform built with eBPF+WASM.
- [statsd](https://github.com/statsd/statsd) - Daemon for easy but powerful stats aggregation.
- [tetragon](https://github.com/cilium/tetragon) - eBPF-based Security Observability and Runtime Enforcement.
- [tobs](https://github.com/timescale/tobs) - tobs - The Observability Stack for Kubernetes. Easy install of a full observability stack into a k8s cluster with a CLI tool or Helm charts.
- [topic](https://github.com/yurirocha15/topic) - Top-like terminal UI that runs inside a container or Kubernetes pod and reports usage against the container's cgroup limits.
- [victoriametrics](https://github.com/VictoriaMetrics/VictoriaMetrics) - VictoriaMetrics: fast, cost-effective monitoring solution and time series database.
- [vistio](https://github.com/nmnellis/vistio) - Visualize your Istio mesh using Netflix's Vizceral.
- [vizceral](https://github.com/Netflix/vizceral) - WebGL visualization for displaying animated traffic graphs.

[↑ Back to top](#table-of-contents)

## Logging

- [beats](https://github.com/elastic/beats) - Beats - Lightweight shippers for Elasticsearch & Logstash.
- [collectbeat](https://github.com/eBay/collectbeat) - Beats with discovery capabilities for environments like Kubernetes.
- [dagger](https://github.com/CloudmindsRobot/dagger) - Dagger is a log query and management system based on Loki.
- [egg](https://github.com/ducc/egg) - The simple error aggregator.
- [elasticsearch](https://github.com/elastic/elasticsearch) - Open Source, Distributed, RESTful Search Engine.
- [fluent-bit](https://github.com/fluent/fluent-bit) - Fast and Lightweight Log/Data Forwarder for Linux, BSD and macOS.
- [fluentd](https://github.com/fluent/fluentd) - Fluentd: Unified Logging Layer (project under CNCF).
- [flume](http://flume.apache.org/) - Flume is a distributed, reliable, and available service for efficiently collecting, aggregating, and moving large amounts of log data.
- [heapster](https://github.com/kubernetes-retired/heapster) - Compute Resource Usage Analysis and Monitoring of Container Clusters.
- [log-pilot](https://github.com/AliyunContainerService/log-pilot) - Collect logs in docker containers.
- [loggie](https://github.com/loggie-io/loggie/) - A lightweight, cloud-native data transfer agent and aggregator.
- [loki](https://github.com/grafana/loki) - Like Prometheus, but for logs.
- [quickwit](https://github.com/quickwit-oss/quickwit) - Open-source & cloud-native log management & analytics.
- [telegraf](https://github.com/influxdata/telegraf) - The plugin-driven server agent for collecting & reporting metrics.
- [vector](https://github.com/vectordotdev/vector) - High-performance observability data router for logs, metrics, and traces.

[↑ Back to top](#table-of-contents)

## Tracing & Profiling

- [appdash](https://github.com/sourcegraph/appdash) - Application tracing system for Go, based on Google's Dapper.
- [jaeger](https://github.com/jaegertracing/jaeger) - Jaeger, a Distributed Tracing System.
- [opencensus](https://github.com/census-instrumentation) - A single distribution of libraries that automatically collect traces and metrics from your app, display them locally, and send them to any backend.
- [opentelemetry](https://github.com/open-telemetry/opentelemetry-specification) - An observability framework for cloud-native software.
- [opentracing](https://github.com/opentracing) - Consistent, expressive, vendor-neutral APIs for distributed tracing and context propagation.
- [pinpoint](https://github.com/naver/pinpoint) - Pinpoint is an open source APM (Application Performance Management) tool for large-scale distributed systems written in Java.
- [sentry](https://github.com/getsentry/sentry) - Sentry is a cross-platform crash reporting and aggregation platform.
- [skywalking](https://github.com/apache/skywalking) - An APM system for tracing, monitoring, diagnosing distributed systems, especially based on microservices, cloud native and container.
- [sofa-tracker](https://github.com/sofastack/sofa-tracer) - SOFATracer is a component for the distributed system call trace. And through a unified traceId logging the logs of various network calls in the invoking link . These logs can be used for quick discovery of faults, service governance, etc.
- [zipkin](https://github.com/openzipkin/zipkin) - Zipkin is a distributed tracing system.

[↑ Back to top](#table-of-contents)

## Security & Compliance

- [agent-evidence-admission](https://github.com/probityai/agent-evidence-admission) - Kubernetes admission policies for OPA/Rego, Kyverno, and sigstore policy-controller that admit or refuse a workload on the in-toto agent execution evidence attached to its image.
- [agent-evidence-vectors](https://github.com/probityai/agent-evidence-vectors) - Conformance vectors and a reference Go verifier for in-toto attestations of AI agent execution, plus SCITT/COSE carriage vectors that keep their own checker until the verifier reads them.
- [apparmor](https://gitlab.com/apparmor/apparmor/-/wikis/home) - AppArmor is an effective and easy-to-use Linux application security system.
- [authenticator](https://github.com/kubernetes-sigs/aws-iam-authenticator) - A tool for using AWS IAM credentials to authenticate to a Kubernetes cluster.
- [awacs](https://github.com/socketkit/awacs) - Next-gen behavior analysis server (think Mixpanel, Google Analytics) with built-in encryption.
- [brood-box](https://github.com/stacklok/brood-box) - CLI tool for running coding agents inside hardware-isolated microVMs with workspace snapshot isolation and egress control.
- [casdoor](https://github.com/casdoor/casdoor) - Identity and access management (IAM) and single sign-on server with OIDC, OAuth 2.0, SAML, CAS, LDAP, RADIUS, SCIM and MFA, with a web UI and a Helm chart
- [cedar](https://github.com/cedar-policy/cedar) - Core implementation of the Cedar language.
- [cert-manager](https://github.com/jetstack/cert-manager) - Automatically provision and manage TLS certificates in Kubernetes.
- [checkov](https://github.com/bridgecrewio/checkov/) - A static analysis tool for infrastructure as code - to prevent misconfigs at build time.
- [clair](https://github.com/quay/clair) - Vulnerability Static Analysis for Containers.
- [cloud-audit](https://github.com/gebalamariusz/cloud-audit) - Fast, opinionated AWS security scanner with 47 curated checks. Each finding includes copy-paste remediation in AWS CLI and Terraform. Features attack chain detection and a diff command for CI/CD pipeline gating.
- [coraza](https://github.com/corazawaf/coraza) - OWASP Coraza WAF is a golang modsecurity compatible web application firewall library.
- [cosign](https://github.com/sigstore/cosign) - Container signing, verification, and provenance powered by Sigstore.
- [darkmoon](https://github.com/ASCIT31/Dark-Moon) - Open source autonomous AI penetration testing platform that orchestrates 80+ offensive tools via Markdown playbooks, with a proof trail per finding.
- [dex](https://github.com/dexidp/dex) - OpenID Connect Identity (OIDC) and OAuth 2.0 Provider with Pluggable Connectors.
- [docker-bench-security](https://github.com/docker/docker-bench-security) - The Docker Bench for Security is a script that checks for dozens of common best-practices around deploying Docker containers in production.
- [dockscan](https://github.com/kost/dockscan) - Dockscan is security vulnerability and audit scanner for Docker installations.
- [drydock](https://github.com/zuBux/drydock) - Drydock provides a flexible way of assessing the security of your Docker daemon configuration and containers using editable audit templates.
- [external-secrets](https://github.com/external-secrets/external-secrets) - Sync secrets from external stores like AWS Secrets Manager or Vault into Kubernetes.
- [falco](https://github.com/falcosecurity/falco) - Behavioral Activity Monitoring With Container Support.
- [firezone](https://github.com/firezone/firezone) - VPN server and Linux firewall built on WireGuard®. Supports SSO, MFA, and user-scoped access rules.
- [galadriel](https://github.com/HewlettPackard/galadriel) - SPIFFE Federation the easy way.
- [go-microvm](https://github.com/stacklok/go-microvm) - Go framework for running OCI images as microVMs via libkrun with embedded runtime, rootfs management, and guest networking.
- [goldfish](https://github.com/Caiyeon/goldfish) - A HashiCorp Vault UI panel written with VueJS and Vault native Go API.
- [grafeas](https://github.com/Grafeas/Grafeas) - Cloud artifact metadata CRUD API and resource specifications.
- [grype](https://github.com/anchore/grype) - A vulnerability scanner for container images and filesystems.
- [guard](https://github.com/appscode/guard) - Kubernetes Authentication WebHook Server.
- [in-toto](https://github.com/in-toto/in-toto) - in-toto is a framework to protect supply chain integrity.
- [infra](https://github.com/infrahq/infra) - Infra provides authentication and access management to servers and Kubernetes clusters.
- [k8guard](https://github.com/k8guard) - An auditing system for Kubernetes.
- [kamus](https://github.com/Soluto/kamus) - An open source, git-ops, zero-trust secret encryption and decryption solution for Kubernetes applications.
- [keycloak](https://github.com/keycloak/keycloak) - Open Source Identity and Access Management For Modern Applications and Services.
- [kratos](https://github.com/ory/kratos) - Next-gen identity server (think Auth0, Okta, Firebase) with Ory-hardened authentication, MFA, FIDO2, profile management, identity schemas, social sign in, registration, account recovery, service-to-service and IoT auth. Can work as an OAuth2 / OpenID Connect Provider. Golang, headless, API-only - without templating or theming headaches.
- [kritis](https://github.com/grafeas/kritis) - Deploy-time Policy Enforcer for Kubernetes applications.
- [kube-bench](https://github.com/aquasecurity/kube-bench) - The Kubernetes Bench for Security is a Go application that checks whether Kubernetes is deployed according to security best practices.
- [kube-lego](https://github.com/jetstack/kube-lego) - Automatically request certificates for Kubernetes Ingress resources from Let's Encrypt.
- [kube2iam](https://github.com/jtblin/kube2iam) - kube2iam provides different AWS IAM roles for pods running on Kubernetes.
- [kubed](https://github.com/appscode/kubed) - A Kubernetes Cluster Operator Daemon.
- [kubernetes-supply-chain-admission](https://github.com/heyvaldemar/kubernetes-supply-chain-admission) - Kyverno admits an image only with a keyless signature, SLSA provenance, an SBOM and a recent scan; native ValidatingAdmissionPolicies refuse other registries, and every pod in the verified namespace while Kyverno is down. Its e2e run refuses 10 planted images and admits the signed one.
- [kubescape](https://github.com/armosec/kubescape) - Kubescape is the first tool for testing if Kubernetes is deployed securely as defined in Kubernetes Hardening Guidance by to NSA and CISA.
- [kubesec](https://github.com/controlplaneio/kubesec) - Security risk analysis for Kubernetes resources.
- [kubiscan](https://github.com/cyberark/KubiScan) - A tool to scan Kubernetes cluster for risky permissions.
- [kyverno](https://github.com/kyverno/kyverno/) - Kubernetes Native Policy Management.
- [locke](https://github.com/sky-cloak/locke) - Keycloak distribution that can run its cache on Redis instead of embedded Infinispan
- [neuvector](https://github.com/neuvector/neuvector) - Kubernetes-native container security platform.
- [notary](https://github.com/theupdateframework/notary) - Notary is a Docker project that allows anyone to have trust over arbitrary collections of data.
- [opa](https://github.com/open-policy-agent/opa) - An open source project to policy-enable your service.
- [opal](https://github.com/permitio/opal) - An administration layer for Policy Engines, detecting changes to both policy and policy data in real time and pushing live updates to your agents.
- [pomerium](https://github.com/pomerium/pomerium/) - Pomerium is a zero-trust context and identity aware access gateway inspired by BeyondCorp.
- [rback](https://github.com/team-soteria/rback) - RBAC in Kubernetes visualizer.
- [rond](https://github.com/rond-authz/rond) - A lightweight container for distributed security policy evaluation.
- [segspec](https://github.com/dormstern/segspec) - Extracts network dependencies from application config files and generates Kubernetes NetworkPolicies with evidence tracing.
- [spiffe](https://github.com/spiffe/spiffe) - The SPIFFE Project.
- [supertokens-core](https://github.com/supertokens/supertokens-core) - Open source alternative to Auth0 / Firebase Auth / AWS Cognito.
- [syft](https://github.com/anchore/syft) - CLI tool and library for generating a Software Bill of Materials from container images and filesystems.
- [teleport](https://github.com/gravitational/teleport) - Certificate authority and access plane for SSH, Kubernetes, web apps, databases and desktops.
- [topaz](https://github.com/aserto-dev/topaz) - Cloud-native authorization for modern applications and APIs.
- [tracekit](https://github.com/Cygnux-Labs/Tracekit) - Policy gate and signed record for AI agent tool calls, run as a Kubernetes sidecar or a central signer: it allows, denies or holds each call for a person and writes a hash-chained log that verifies offline.
- [trivy](https://github.com/aquasecurity/trivy) - Scanner for vulnerabilities in container images, file systems, and Git repositories, as well as for configuration issues and hard-coded secrets.
- [trivy-action](https://github.com/aquasecurity/trivy-action) - Runs Trivy as GitHub action to scan your Docker container image for vulnerabilities.
- [trousseau](https://github.com/oleiade/trousseau) - File based encrypted key-value store.
- [trust-manager](https://github.com/cert-manager/trust-manager) - trust-manager is an operator for distributing trust bundles across a Kubernetes cluster.
- [vault](https://github.com/hashicorp/vault) - A tool for managing secrets.
- [vilicus](https://github.com/edersonbrilhante/vilicus) - Vilicus is an open source tool that orchestrates security scans of container images(docker/oci) and centralizes all results into a database for further analysis and metrics.

[↑ Back to top](#table-of-contents)

## Reliability & Chaos Engineering

- [chaos-mesh](https://github.com/chaos-mesh/chaos-mesh) - A Chaos Engineering Platform for Kubernetes.
- [chaosblade](https://github.com/chaosblade-io/chaosblade) - An easy to use and powerful chaos engineering experiment toolkit.
- [chaosmonkey](https://github.com/Netflix/chaosmonkey) - Chaos Monkey is a resiliency tool that helps applications tolerate random instance failures.
- [chaostoolkit](https://github.com/chaostoolkit/chaostoolkit/) - An Open API to Chaos Engineering.
- [concurrency-limits](https://github.com/Netflix/concurrency-limits) - Java Library that implements and integrates concepts from TCP congestion control to auto-detect concurrency limits to achieve optimal throughput with optimal latency.
- [hystrix](https://github.com/Netflix/Hystrix) - Hystrix is a latency and fault tolerance library designed to isolate points of access to remote systems, services and 3rd party libraries, stop cascading failure and enable resilience in complex distributed systems where failure is inevitable.
- [krkn](https://github.com/krkn-chaos/krkn) - Chaos and resiliency testing tool for Kubernetes with a focus on improving performance under failure conditions. A CNCF sandbox project.
- [kubediag](https://github.com/kubediag/kubediag) - Problem diagnosis and operation orchestration for Kubernetes.
- [kubedoom](https://github.com/storax/kubedoom) - Kill Kubernetes pods by playing Id's DOOM!
- [litmus](https://github.com/litmuschaos/litmus) - Litmus helps SREs and developers practice chaos engineering in a Cloud-native way.
- [metersphere](https://github.com/metersphere/metersphere) - MeterSphere is an End-to-End open source continuous testing platform.
- [powerfulseal](https://github.com/powerfulseal/powerfulseal)- A powerful testing tool for Kubernetes clusters.
- [ratelimit](https://github.com/envoyproxy/ratelimit) - Go/gRPC service designed to enable generic rate limit scenarios from different types of applications.
- [rider](https://github.com/hango-io/rider) - SDK for Envoy Lua extensions.
- [sentinel](https://github.com/alibaba/sentinel) - A powerful flow control component enabling reliability, resilience and monitoring for microservices.
- [testkube](https://github.com/kubeshop/testkube) - Kubernetes-native framework for test definition and execution.
- [toxiproxy](https://github.com/shopify/toxiproxy) - A TCP proxy to simulate network and system conditions for chaos and resiliency testing.

[↑ Back to top](#table-of-contents)

## Dashboards & Portals

- [backstage](https://github.com/backstage/backstage) - Backstage is an open platform for building developer portals.
- [breeze](https://github.com/wise2c-devops/breeze) - Wise2C ansible playbook for Kubernetes cluster installation.
- [choerodon](https://github.com/choerodon/choerodon) - The open source PaaS for Kubernetes.
- [cloudfoundry](https://github.com/cloudfoundry) - Cloud Foundry is an open source, multi cloud application platform as a service (PaaS) governed by the Cloud Foundry Foundation.
- [conjure-up](https://github.com/conjure-up/conjure-up) - Deploying complex solutions, magically.
- [dashboard](https://github.com/kubernetes/dashboard) - General-purpose web UI for Kubernetes clusters.
- [headlamp](https://github.com/kubernetes-sigs/headlamp) - Easy-to-use and extensible Kubernetes web UI
- [jet-pilot](https://github.com/unxsist/jet-pilot) - Open-source Kubernetes desktop client with multi-cluster views, a resource graph, structured logs and a built-in kubectl terminal.
- [k100s](https://github.com/AndrewVos/k100s) - Free, open-source desktop Kubernetes app for browsing pods, streaming logs, and opening pod shells.
- [karpor](https://github.com/KusionStack/karpor) - Intelligence for Kubernetes. World's most promising Kubernetes Visualization Tool for Developer and Platform Engineering teams.
- [kdash](https://github.com/kdash-rs/kdash) - A simple and fast dashboard for Kubernetes.
- [kqeen](https://github.com/Mirantis/kqueen) - Kubernetes queen - cluster manager.
- [kubediagrams](https://github.com/philippemerle/KubeDiagrams) - A CLI tool to generate Kubernetes architecture diagrams automatically from Kubernetes manifest files, kustomization files, Helm charts, helmfile descriptors, and actual cluster state.
- [kubermatic](https://github.com/kubermatic/kubermatic) - The Central Kubernetes Management Platform For Any Infrastructure.
- [kubernator](https://github.com/smpio/kubernator) - Alternative Kubernetes UI.
- [kubespade](https://github.com/kubespade/kubespade) - Free open-source Kubernetes desktop client for Mac, Windows, and Linux with resource browsing, logs, exec, YAML, Helm, and optional MCP AI.
- [kubesphere](https://github.com/kubesphere/kubesphere) - Enterprise Container Managent Platform.
- [kubestellar](https://github.com/kubestellar/console) - KubeStellar Console is an AI-powered multi-cluster Kubernetes dashboard with natural language operations, MCP support, and GitOps deployment management.
- [kubevious](https://github.com/kubevious/kubevious) - Kubevious - application centric Kubernetes UI and continuous assurance provider.
- [kuui](https://github.com/viveksinghggits/kuui) - UI that can be used to edit configmaps/secrets of your kubernetes cluster.
- [nubis](https://github.com/windevase/nubis) - Windows desktop client for Kubernetes, SSH and RDP with per-cluster encrypted kubeconfigs, pod shells and logs, cluster discovery across EKS, GKE, AKS, OKE and TKE, and an approval-gated Claude Code panel.
- [oneinfra](https://github.com/oneinfra/oneinfra) - Kubernetes as a Service.
- [opendcp](https://github.com/weibocom/opendcp) - Docker platform developed by weibo.
- [openshift](https://github.com/openshift/origin) - Enterprise Kubernetes for Developers.
- [portainer](https://github.com/portainer/portainer) - Simple management UI for Docker.
- [radar](https://github.com/skyhook-io/radar) - Modern Kubernetes visibility tool with multi-cluster topology, image filesystem viewer, Helm and GitOps management, and built-in MCP server.
- [rainbond](https://github.com/goodrain/rainbond) - Serverless PaaS , A new generation of easy-to-use cloud management platforms based on kubernetes.
- [rancher](https://github.com/rancher/rancher) - Complete container management platform.
- [statusbay](https://github.com/similarweb/statusbay) - Kubernetes deployment visibility like a pro.
- [wayne](https://github.com/Qihoo360/wayne) - Web UI for Kubernetes multi-clusters.

[↑ Back to top](#table-of-contents)

## Tutorials & Learning

- [aws-eks-best-practices](https://github.com/aws/aws-eks-best-practices/) - A best practices guide for day 2 operations, including operational excellence, security, reliability, performance efficiency, and cost optimization.
- [aws-workshop-for-kubernetes](https://github.com/aws-samples/aws-workshop-for-kubernetes) - AWS Workshop for Kubernetes.
- [dapr-quickstarts](https://github.com/dapr/quickstarts) - Runnable Dapr examples for workflow, pub/sub, state management, service invocation and other building blocks in several languages.
- [developer-roadmap](https://github.com/kamranahmedse/developer-roadmap) - Interactive roadmaps, guides and other educational content to help developers grow in their careers.
- [devops-daily](https://github.com/The-DevOps-Daily/devops-daily) - Open-source DevOps learning site with articles, browser terminal simulators for Docker, Kubernetes and Linux, quizzes and flashcards.
- [envoy-steps](https://github.com/datawire/envoy-steps) - Envoy Step by Step.
- [falco-analyze-audit-log-from-k3s-cluster](https://github.com/developer-guy/falco-analyze-audit-log-from-k3s-cluster) - Detect intrusions that happened in your Kubernetes cluster through audit logs using Falco.
- [istio-index-conf2018](https://github.com/todkap/istio-index-conf2018) - Istio is not just for Microservices: Secure your Kubernetes services using Istio Service Mesh.
- [istio-ingress-tutorial](https://github.com/kelseyhightower/istio-ingress-tutorial) - How to run the Istio Ingress Controller on Kubernetes.
- [istio-service-mesh-workshop](https://github.com/layer5io/istio-service-mesh-workshop) - Using Istio Workshop.
- [istio-tutorial](https://github.com/redhat-developer-demos/istio-tutorial) - Istio Tutorial for Java Microservices.
- [istio101](https://github.com/IBM/istio101) - Istio 101 workshop from IBM.
- [ks](https://github.com/red-gate/ks) - A series of Kubernetes walk-throughs.
- [kube-ladder](https://github.com/caicloud/kube-ladder) - Learning Kubernetes, The Chinese Taoist Way.
- [kubeadm-workshop](https://github.com/luxas/kubeadm-workshop) - Showcasing a bare-metal multi-platform kubeadm setup with persistent storage and monitoring.
- [kubernetes-handbook](https://github.com/rootsongjc/kubernetes-handbook) - Kubernetes handbook and cloud native application architecture practice guide (written in Chinese).
- [kubernetes-java-simple](https://github.com/arun-gupta/kubernetes-java-sample) - Kubernetes Hands-on Workshop for Java Developers.
- [kubernetes-on-aws](https://github.com/zalando-incubator/kubernetes-on-aws) - Deploying Kubernetes on AWS with CloudFormation and Ubuntu.
- [kubernetes-security-best-practice](https://github.com/freach/kubernetes-security-best-practice) - Kubernetes Security - Best Practice Guide.
- [kubernetes-the-hard-way](https://github.com/kelseyhightower/kubernetes-the-hard-way) - Bootstrap Kubernetes the hard way on Google Cloud Platform. No scripts.
- [kubicorn](https://github.com/kubicorn/kubicorn) - Create, manage, snapshot, and scale Kubernetes infrastructure in the public cloud.
- [mosn-tutorial](https://github.com/mosn/mosn-tutorial) - Tutorial for MOSN and Istio Service Mesh.
- [snowopslabs](https://github.com/snowops-oss/snowopslabs) - Kubernetes platform-engineering simulator that builds a production-shaped cluster locally, injects reversible faults and grades the fix against the live cluster.
- [ultimate-devops-guide](https://github.com/mchittineni/ultimate-devops-guide) - DevOps, SRE, Kubernetes, cloud and platform engineering interview questions, each with a short answer, trade-offs, a runnable example and likely follow-ups
- [wyrcan-roadmap](https://github.com/Wyrcan-io/roadmap) - Text-first 12-stage engineering curriculum covering Linux, Docker, AWS, Terraform, Kubernetes, and MLOps.

[↑ Back to top](#table-of-contents)

## Contribute

This website is hosted on GitHub Pages within [rootsongjc/awesome-cloud-native](https://github.com/rootsongjc/awesome-cloud-native) repository.

Please take a quick gander at the **[contribution guidelines](https://github.com/rootsongjc/awesome-cloud-native/blob/main/CONTRIBUTING.md)** first. Thanks to all **[contributors](https://github.com/rootsongjc/awesome-cloud-native/graphs/contributors)**, you rock 🤟!
