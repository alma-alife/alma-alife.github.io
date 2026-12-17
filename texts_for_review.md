# ALMA website texts, state after review

## Start page

Explore artificial life methods for your problem
Artificial life offers a wide range of computational approaches, from evolutionary algorithms and swarm systems to cellular automata and physical computing. But which of these approaches could be useful for your problem?
ALMA helps you explore this question. Describe what you want to achieve, what you know about your system and the constraints you face. Based on published research and documented applications, ALMA shows which methods may be suitable, where difficulties could arise and what you may still need to consider.
ALMA supports method selection but does not rank methods or guarantee their suitability. It is based on the accompanying research paper, with all assessment calculations performed in your browser.

About ALMA. The assessment compares a stated problem with role-specific applicability conditions of nine method families derived from literature, and with twenty-one documented applications from autonomous and robotic systems, biomedical and life sciences, unconventional computing substrates and games. It is described in ALMA: Artificial Life Method Assessment for Practitioners and Researchers (Frischknecht-Gruber, Senn, Reif and Fischer, Frontiers in Complex Systems, submitted). This page runs the released script alife_filter.py unchanged on the data files case_data.csv, family_properties.csv, roles.csv and suitability.csv. Nothing you enter leaves your browser.

## Purposes (first page)

**OPT** Find a solution that performs well against a measurable goal

Optimisation. You have an explicit objective, such as the shortest schedule, the lightest design or the fewest violations, and want the solution that scores best on it.

**DIV** Explore different solutions and see which kinds perform well

Diversity and illumination. Instead of one best answer you want a collection that covers different behaviours or designs, each as good as possible, or a map that shows which kinds of solution perform well. This needs a way to say how solutions differ, asked later.

**EXP** Explore or explain how a system behaves

Exploration and explanation. You want to find out which patterns a set of local rules can produce, or whether a hypothesised mechanism reproduces something observed. The method serves as a model of the system, not as a problem solver.

**DEC** Create coordinated behaviour through local interactions or physical properties

Decentralised behaviour and embodied control. The behaviour should come from local interactions among many units, as in a robot swarm, or from the physical properties of a body, as in soft robotics, so that little or no central control is needed.

**GEN** Generate designs, scenarios, content or data

Generation. The method should produce artefacts, usually several, diverse or continuing, such as test scenarios, shapes, game content or signals. If you want exactly one best artefact, choose optimisation instead.

**CMP** Use the dynamics of a system to process information

Computation in dynamical substrates. A simulated or physical system with rich dynamics does the computation, for example prediction or classification of a signal, and only a simple readout is trained.

## Question pages

### What kind of result does your application require?

The form of the expected outcome, a single result, a range of solutions or an explanation of system behaviour, helps determine which methods are relevant.

**Do you have a specific goal that can be measured or evaluated?** (objective_definable)

Options: yes, there is a measurable goal / no, I want to understand or explore behaviour without optimising a predefined goal

Explanation: A measurable goal can also be read from behaviour, for example how often players use a generated item. If you want to understand a system rather than reach a target, answer no.

**What kind of result are you looking for?** (solution_space)

Options: the best solution for the goal / one result, such as a prediction, a trained output or a collective behaviour / several acceptable solutions / a collection covering different kinds of solutions / an open-ended stream of novelty / I want to understand how a system behaves rather than find a solution

Explanation: The best solution for a goal is optimisation. One result applies when the application needs a single output without optimising it. Several acceptable solutions is typical when generating designs or scenarios. A collection by kind means you want to see the best solution for each type of behaviour. Open-ended means there is no end state and novelty should keep appearing.

### What is the system like?

These questions describe the thing you work on, not the method.

**What kind of system are you working with?** (system_structure)

Options: individual items such as plans, designs, scenarios or programs, even if several are generated / many interacting units: robots, agents, cells, people / a physical or simulated system whose own dynamics do the work

Explanation: Choose the first if the result is an item or a set of items that can be judged on their own. Choose the second if the behaviour of interest comes from interactions among many units. Choose the third if a material, a body or a fleet is itself used for computation or control.

**In what environment will the method be implemented?** (substrate)

Options: software: simulation, program, game / a physical device, material or robot / software that controls physical equipment / living cells or tissue

Explanation: The environment affects how the system can be observed and evaluated. Physical and biological implementations may introduce measurement noise and substrate-specific limitations.

**If there are many units, how do they interact?** (interaction_scope)

Options: each unit only with its neighbours / every unit with every other / both

Explanation: Leave open for individual items. Cellular automata and many swarm robotics approaches rely on local interactions, while swarm optimisation can also use information shared across the search population.

**If there are many units, are they identical?** (agent_heterogeneity)

Options: identical units / different units / not applicable

Explanation: Swarm methods typically assume simple identical units, heterogeneous swarms are possible.

**Does the spatial arrangement of components affect the behaviour?** (spatially_explicit)

Options: yes, positions and distances are part of the problem / no

Explanation: Spatial structure is relevant when positions, distances or neighbourhood relations influence interactions. Classical cellular automata, for example, operate on a regular lattice.

**If there are many units, approximately how many?** (system_scale)

Options: relatively small, such as a team of robots or a few hundred agents / large, such as thousands of robots or a whole population

Explanation: The number of interacting entities affects computational cost and scalability, particularly in agent-based simulations.

**If there are many units, do they communicate?** (communication_mode)

Options: no, they only sense / yes, by messages / yes, through changes to a shared environment

Explanation: Indirect communication is how ants coordinate through pheromone or how construction robots react to what has been built.

### What is known about the system?

Methods differ in the information they require. Some rely on observed responses or direct evaluations, others require an explicit representation of the underlying mechanisms.

**How well do you understand how the system behaves?** (dynamics_knowledge)

Options: fully, the rules are specified / partly, the mechanism is a hypothesis or parameters are uncertain / I can observe its responses, but I do not know the internal mechanism

Explanation: Some methods can work without a detailed model of the system. Evolutionary methods need a way to evaluate candidate solutions, while reservoir and morphological computation require suitable observable signals. Modelling approaches need a hypothesis about the mechanism.

**Do you have a model that predicts how the system responds?** (model_available)

Options: yes / partly / no, only measurements or trials

Explanation: For cellular automata and agent-based models the model is the thing you build, so answer by whether you can specify the rules.

**How much of what happens inside can you observe?** (observability)

Options: everything relevant / some signals / almost nothing beyond local information

Explanation: Reservoir and morphological computation need observable states. Robots without global position have low observability.

**How noisy are your measurements?** (noise_level)

Options: low / high

Explanation: High noise is typical for physical and biological systems and usually comes with a need for robustness.

**Is the task about signals or sequences in time?** (task_temporal)

Options: yes / no

Explanation: Temporal dependencies are central to applications such as forecasting, control and signal processing, and are a defining condition for computation in dynamical substrates.

**Does the same input give different outcomes?** (stochasticity)

Options: no, it is deterministic / yes, it is stochastic

Explanation: Stochastic outcomes generally require repeated runs to estimate variability and to distinguish systematic effects from random variation.

### What data and evaluation resources are available?

Methods differ in their reliance on observed data, supervised targets and repeated evaluations of candidate solutions. The availability and cost of these resources can constrain their practical use.

**How costly or time-consuming is it to evaluate one candidate?** (evaluation_cost)

Options: seconds: a short simulation, a formula, a measurement / minutes to hours / a full simulation run, a physical trial or a long experiment

Explanation: Cost is the effort of one evaluation, whether a simulation, a physical trial or a measurement, not its kind. Population-based methods evaluate thousands of candidates, so high cost usually implies a fixed budget, surrogate models or computation in advance.

**Can candidates be tried out in a simulation?** (simulation_available)

Options: yes / no simulation is available

Explanation: Without a simulation, candidates must be evaluated through another available method, such as direct trials, measurements or an analytical evaluation.

**What data do you have?** (data_availability)

Options: plenty: logs, measurements, labelled examples / observed patterns to compare a model against / few observations / none, trying out candidates produces all information

Explanation: For computation tasks, reservoir and morphological approaches need examples of the desired output to train a readout, and even a small dataset may be sufficient. Observed patterns help constrain and validate models of system behaviour.

### Which operational constraints must be met?

Timing, hardware and resource requirements can determine whether an otherwise suitable method is practical.

**When will the method run?** (operating_mode)

Options: before use, in advance / during operation / computed in advance, then used or updated during operation

Explanation: Most families compute in advance. Online use then means a precomputed result that is applied or refined during operation.

**Is there a real-time constraint?** (timing_constraint)

Options: no / yes

Explanation: Real-time operation means the result must be produced or updated within a limited time. Some methods operate directly in real time, others prepare solutions in advance.

**Will the result be used on hardware?** (transfer_to_physical)

Options: no / yes, computed in simulation and then transferred / yes, evaluated directly on the hardware

Explanation: Every documented transfer from simulation to hardware reported a gap between simulated and real behaviour. Direct evaluation avoids the gap but faces noise and few signals.

**What is the scarcest resource?** (resource_constraints)

Options: none / time, a fixed budget / computing power / energy / hardware or physical trials

Explanation: A fixed time budget together with expensive evaluation is the most common constraint in the documented cases.

**How precise must the result be?** (precision_required)

Options: some deviation from the target is acceptable / high precision

Explanation: Physical embodiment can simplify control, although the achievable precision depends on the dynamics and actuation of the body.

**Must the result withstand variation or damage?** (robustness_required)

Options: yes / no

Explanation: For example a gait that still works on a damaged robot or a design that survives fabrication.

**Must the system keep working when units fail?** (fault_tolerance_required)

Options: yes / no

Explanation: Fault tolerance is particularly relevant to distributed systems in which individual units may fail without disrupting the overall task.

**Must the result change during operation?** (adaptation_required)

Options: yes / no

Explanation: Adaptation goes beyond robustness: the result has to respond to events after deployment.

**Should the behaviour arise from local interactions?** (emergence_required)

Options: yes, I want system-level behaviour that no unit produces alone / no, any way of producing it is fine

Explanation: Self-assembly, traffic waves and patterns grown from local rules are emergent. This is the mechanism of cellular automata, agent-based models and swarms.

### What requirements apply to interpreting and validating the results?

The required level of interpretability, validation and regulatory evidence depends on the application. These requirements must be considered separately from the guarantees a method can provide.

**Must the result be assured?** (assurance_required)

Options: yes, it feeds a decision whose correctness has to be argued / no

Explanation: Safety cases, policy decisions and clinical processes are examples.

**Are there regulatory or certification requirements for using the result?** (certification_context)

Options: yes / no

Explanation: Automotive safety, medical devices and clinical laboratories are examples.

**Must people understand why the result is what it is?** (interpretability_required)

Options: yes / no

Explanation: Planners, engineers or scientists who have to accept the result rather than only use it.

### Method-specific modelling requirements

The following questions concern possible representations of the problem rather than its fixed characteristics. They are relevant only to certain method families and may remain unspecified.

**Can you describe how solutions differ using a small set of measurable features?** (behaviour_descriptor_definable)

Options: yes / no

Explanation: Such features say what kind of solution something is, not how good it is: the share of urgent jobs per machine, the fraction of time a leg touches the ground, the number of turns in a road. Such features are essential for methods that explore behavioural diversity, and map-based methods organise solutions according to them.

**Do these features have known finite ranges?** (behaviour_space_bounded)

Options: yes / no

Explanation: Grid-based methods such as MAP-Elites need defined feature ranges. Other diversity methods do not necessarily have this requirement. Leave open if you answered no above.

**Can the system be represented as a regular grid of identical cells?** (structural_regularity)

Options: yes / no

Explanation: Road cells, pixels or grid cells of a material. Classical cellular automata use a regular lattice of cells, and a general network is not necessarily such a lattice. Generative rules also favour structures with repeated or symmetric parts, but do not require it.

## Family descriptions (results page)

### Evolutionary computation

Improves a population of candidate solutions by varying them and keeping the better ones, like breeding. It needs a way to encode candidates, operators to vary them and an evaluation that says which is better, and it must be able to evaluate many candidates. It does not require gradients or a detailed model of the system, provided candidate solutions can be represented and evaluated. Evolutionary computation does not guarantee a global optimum. Evaluation often dominates computational cost, and performance depends strongly on the choice of representation.

### Evolutionary search for novelty and diversity

Searches for a collection of different solutions, or for the best solution of each kind, instead of one optimum. It needs a behaviour descriptor, a few measurable features that say what kind of solution a candidate is, and an evaluation. Map-based variants also need to know the range of these features in advance. The result is only as useful as the chosen features, filling a map can take millions of evaluations, and not every cell of a map gets filled.

### Cellular automata

A grid of identical cells, each updated by the same local rule from the states of its neighbours, from which global patterns emerge. It needs a system that can be represented as a regular grid with local interactions and discrete states, and a rule, which must be specified or found by search. Little can be deduced about the global behaviour from the rule, so behaviour is usually found by simulation, and results can depend on grid size and boundaries.

### Agent-based and individual-based models

Simulates many individual entities following rules, so that system-level behaviour emerges from their interactions. It needs identifiable entities whose states and behaviour can be specified, and an environment they interact in. Observed patterns help guide and validate the model, but suitable observations are not always available. Many entities are expensive to simulate, different rules can reproduce the same pattern, and a single run is one realisation of a stochastic process.

### Swarm and collective systems

Obtains coordinated behaviour or a solution from many simple units acting on local information, as ants or flocks do. For a collective behaviour it needs units that sense and act locally. For optimisation it needs an explicit objective and a problem whose solutions can be built from components or placed in a search space. There is no general procedure to derive individual rules from a desired collective behaviour, convergence speed is not guaranteed, and behaviour that works in simulation can degrade on real robots.

### Digital evolution and artificial ecosystems

Populations of self-replicating programs that mutate, reproduce and compete, used as experimental systems for questions about evolution. It needs a question about evolutionary or ecological processes that can be posed in a population of competing programs. Its primary purpose is to investigate evolutionary processes rather than to optimise a predefined artefact. What evolves depends on the design of the platform, evolutionary success need not match the experimenter's intention, and open-ended outcomes are hard to compare statistically.

### Developmental and generative systems

Grows complex structures or patterns from compact rules, as a plant grows from a seed, or encodes them as compositions of simple functions. It needs a generative representation from which structures can be produced, a way to evaluate or compare them, and, if the rules are to be found rather than written, a search method with affordable evaluation. Different rules can produce the same structure, growth outcomes can depend on timing and perturbations, and evaluation can require human judgement or costly simulation.

### Reservoir computing

Drives a fixed dynamical system, the reservoir, with an input signal and trains only a simple readout of its state. It needs a task about sequences in time, a supervised training signal for the readout, observable reservoir states and a reservoir with enough nonlinearity and memory. The reservoir can be a physical system. Designing a good reservoir is poorly understood, its memory is limited, and physical reservoirs are sensitive to noise and input scaling.

### Morphological computation

Uses the shape, material and dynamics of a physical body to take over part of a computation or of a control task, potentially reducing the complexity of the explicit controller. It needs a body with rich nonlinear dynamics, a control or computation task on sequences in time, and for computation many observable signals from the body and a supervised target. The solution is tied to one physical body, control may be less precise, and there are no general rules yet for designing a body for a given task.

## Practical considerations (shown only when triggered)

Each evaluation is expensive and your time is limited. The documented applications under these conditions fixed the budget in advance, used surrogate models or computed in advance.

You need the result during operation. The families that fit compute in advance and then provide a result that is used or updated online.

You need assurance or certification. No method family guarantees it. In the documented applications it came from outputs that people can inspect, such as decision trees or maps, and from empirical validation. Plan for both from the start.

