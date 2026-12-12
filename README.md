# Learning LangGraph — Daily Log

A public log of me learning AI engineering, one day at a time. I’m starting with LangGraph and will keep adding daily notes, code, and lessons learned.

**Repository:** [base2ghost/learning-langgraph](https://github.com/base2ghost/learning-langgraph)  
**Tutorial I’m following:** [YouTube — LangGraph tutorial](https://www.youtube.com/watch?v=jGg_1h0qzaM)

More days will be added as I go.

---

### Code

Check out the tutorial implementation and my calculator exercise here:  
[github.com/base2ghost/learning-langgraph](https://github.com/base2ghost/learning-langgraph)

---

## Day 1 — Getting Started

This is Day 1 of me learning AI — well, more specifically, learning frameworks that help with AI engineering. I’m following the tutorial above and posting my progress for public learning.

### What is LangGraph?

From the official description:

> “It balances agent control with agency. Designs agents that reliably handle complex tasks. It’s an agent runtime and low-level orchestration framework.”

Basically, you build graphs where each node represents a task. I got an A+ in Data Structures, so I should be good :D

### What I did today

- Woke up at 7 AM and started learning on my 4 GB RAM laptop.
- Watched the tutorial. I’d usually suggest a full-body workout before this, but that wasn’t part of my routine today.
- The video starts with some theory, which is fine, but if I were teaching, I’d probably get to the code sooner.
- Learned the basics of creating a single node that connects from `START` to `END`.
- Learned that when you run the program, it runs a method based on the variables available in the `AgentState` object.
- `AgentState` is a `TypedDict` class that can contain several properties for the agent to work with.
- The video suggested writing descriptions inside node methods using triple double quotes — docstrings, I think. I don’t really care about the name; I just code. This matters because we’ll eventually connect an LLM to the graph, and it’ll understand what each node does based on those descriptions.

---

## Day 2 — Working with Multiple Inputs and State

Today I started working with more complex state structures and learned how to handle multiple inputs inside a LangGraph node.

Instead of passing just one message to the graph, I experimented with passing different types of information, processing them together, and returning a result.

### What I learned

- You can define multiple properties inside `AgentState`, each with its own data type.
- `List[int]` lets us define a field that contains a list of integers.
- A node can access multiple properties from the shared state and use them together.
- Learned about `set_entry_point()` and `set_finish_point()`, which provide a straightforward way to define where graph execution starts and finishes.
- The graph can process an input state, modify it, and return the updated state through `app.invoke()`.
- Started experimenting with Python's `match-case` statement to implement different operations inside a node.

### Tutorial implementation — Processing multiple inputs

The tutorial's example takes a list of numbers and a name, calculates their sum, and generates a personalized response.

Our state now contains three properties:

| Property | Type        | Purpose            |
| -------- | ----------- | ------------------ |
| `values` | `List[int]` | Numbers to process |
| `name`   | `str`       | User's name        |
| `result` | `str`       | Generated response |

The `process_values()` node reads the information from the state, calculates the sum using Python's built-in `sum()` function, and stores the result in the `result` field.

For example:

**Input:**

```python
{
    'values': [1, 2, 3, 4],
    'name': 'Pouria'
}
```

**Output:**

```text
Hi there Pouria! Your sum is 10
```

### My exercise — Building a simple calculator

I decided to take the tutorial's example a little further.

Instead of having a node that always calculates the sum, I wanted to build a simple calculator that could perform different operations depending on the input.

I added an `operation` field to the state and created a nested `calculate()` function inside my `calculator_node()`.

Using Python's `match-case`, I implemented two operations:

- `+` — Adds all the numbers together using `sum()`.
- `*` — Multiplies all the numbers together using a loop.

The calculator now accepts a name, a list of numbers, and an operation, then generates a personalized response containing the answer.

**Example input:**

```python
{
    'name': 'Jack Sparrow',
    'values': [1, 2, 3, 4],
    'operation': '*'
}
```

**Expected output:**

```text
Hi Jack Sparrow, your answer is: 24
```

### What changed architecturally?

Compared to Day 1, there are a few interesting differences:

1. **More complex state:** We're no longer limited to a single string. Our state can contain multiple properties with different data types.
2. **More flexible nodes:** A node can now use multiple pieces of information to perform its task.
3. **Conditional logic:** The calculator demonstrates how a node can make decisions based on the state it receives.
4. **Simpler graph wiring:** Instead of manually connecting `START` and `END` using edges, we used `set_entry_point()` and `set_finish_point()`.

The graph still has only one node, but that node is becoming more capable.

---

## Day 3 — Working with Multiple Nodes and Sequential Execution

Today I moved from building graphs with a single node to building graphs with multiple nodes that execute one after another.

The interesting part is that all these nodes work with the same shared state. Each node can read information from it, modify it, and pass the updated state to the next node.

### What I learned

- A LangGraph application can contain multiple nodes, each responsible for a different task.
- Nodes can share and modify the same state throughout graph execution.
- `add_edge()` allows us to define the execution order between nodes.
- `set_entry_point()` determines which node executes first.
- `set_finish_point()` determines which node marks the end of the graph.
- A state field can contain a list, allowing different nodes to append their own results.
- The execution order matters because later nodes can use information added by earlier nodes.

### Tutorial implementation — A two-node sequence

The tutorial's example introduces a graph with two nodes:

- `first_node()` initializes the `result` list and adds a greeting using the user's name.
- `second_node()` appends another message containing the user's age.

Both nodes operate on the same `AgentState`.

Our state now contains:

| Property | Type        | Purpose                         |
| -------- | ----------- | ------------------------------- |
| `name`   | `str`       | User's name                     |
| `age`    | `int`       | User's age                      |
| `result` | `List[str]` | Messages generated by the nodes |

The graph follows this execution sequence:

```text
START
  |
  v
first_node
  |
  v
second_node
  |
  v
END
```

Notice that we don't need to manually pass the result from `first_node()` to `second_node()`. LangGraph manages the shared state as the graph executes.

**Example input:**

```python
{
    'name': 'Pouria',
    'age': 21
}
```

**Expected result:**

```python
[
    'Hi Pouria!',
    'You are 21 years old!'
]
```

### My exercise — Building a three-node interactive system

I wanted to take the idea further, so I built a small interactive program that collects information from the user and processes it through three separate nodes.

Instead of manually providing the input dictionary, I created a function that collects the information directly from the terminal.

The state now contains:

| Property | Type        | Purpose                         |
| -------- | ----------- | ------------------------------- |
| `name`   | `str`       | User's name                     |
| `age`    | `int`       | User's age                      |
| `skills` | `List[str]` | User's skills                   |
| `output` | `List[str]` | Messages generated by the nodes |

I divided the program into three nodes:

**1. `first_node()` — Welcome message**

Initializes the `output` list and adds a personalized welcome message using the user's name.

**2. `second_node()` — Age information**

Appends a message containing the user's age.

**3. `third_node()` — Skills information**

Processes the list of skills and appends a message describing the user's skills.

I also experimented with nested functions to organize the program into smaller responsibilities.

For example, `third_node()` contains a `get_skills()` function that builds a readable string from the skills list.

### Graph architecture

Unlike the tutorial's two-node example, my exercise uses three nodes:

```text
START
  |
  v
first
  |
  v
second
  |
  v
third
  |
  v
END
```

Each node contributes another piece of information to the shared `output` list.

### What changed architecturally?

Compared to Day 2, the biggest difference is how responsibilities are distributed.

1. **Multiple nodes:** Instead of doing everything inside one function, we can divide a workflow into independent processing steps.
2. **Sequential execution:** Edges determine the order in which those steps execute.
3. **Shared state:** Each node can access information produced by previous nodes.
4. **List-based output:** Nodes can append multiple messages to a shared collection instead of overwriting a single string.
5. **Interactive input:** The program can collect information dynamically instead of relying on hardcoded input values.

The graph is starting to look more like an actual workflow: different components perform different tasks, and their results contribute to a common output.

### A few things to improve

There are still some things I want to improve in this exercise:

- Properly convert and validate the user's age instead of relying on `type: ignore`.
- Improve how the skills list is formatted, especially when it contains repeated values.
- Separate input collection, graph construction, execution, and output formatting more cleanly.

The point of these exercises is to experiment, understand the underlying concepts, and gradually improve the architecture.

---

## Day 4 — Conditional Routing and Building a Calculator

Today I learned how to make a LangGraph workflow choose between different execution paths depending on the input.

Until now, my graphs mostly followed a predefined sequence. This time, I introduced conditional edges, which allow the graph to decide which node should execute next.

I used this concept to build a calculator that can perform different arithmetic operations.

### What I learned

- `START` and `END` can be used to explicitly define the beginning and end of a graph.
- `add_conditional_edges()` allows a graph to select its next node based on a routing function.
- A routing function can inspect the shared state and return the name of the next node.
- The conditional edge mapping connects the router's return value to an actual graph node.
- Different execution paths can converge on a shared node afterward.
- A pass-through node can preserve the state while serving as a routing point in the graph.

### Tutorial implementation — A two-operation calculator

The tutorial's example accepts two numbers and an operation, then routes execution to the appropriate arithmetic node.

Our state contains:

| Property    | Type        | Purpose             |
| ----------- | ----------- | ------------------- |
| `num1`      | `int`       | First number        |
| `num2`      | `int`       | Second number       |
| `operation` | `str`       | Requested operation |
| `answer`    | `int`       | Calculation result  |
| `output`    | `List[str]` | Formatted output    |

The graph contains four nodes:

- `router` — Determines which arithmetic operation should run.
- `add` — Adds the two numbers.
- `sub` — Subtracts the second number from the first.
- `output` — Formats the calculation result.

The router node itself uses a simple pass-through lambda:

```python
lambda state: state
```

The actual routing decision happens inside `router_node()`, which examines `state['operation']` and returns either `'add'` or `'sub'`.

### Graph architecture

```text
             START
                |
                v
              router
                |
          Conditional
           /       \
          v         v
        add         sub
          \         /
           v       v
             output
                |
                v
               END
```

**Example input:**

```python
{
    'num1': 10,
    'num2': 5,
    'operation': '+'
}
```

**Output:**

```text
10 + 5 = 15
```

### My exercise — Building a multi-number calculator

I decided to extend the tutorial's calculator instead of just copying it.

This time, I wanted to accept an arbitrary list of numbers and support four operations:

- `+` — Addition
- `-` — Subtraction
- `*` — Multiplication
- `/` — Division

I also implemented input validation so users cannot enter an unsupported operation or a non-integer value through the terminal interface.

### What changed in my exercise?

**1. Dynamic input collection**

Instead of asking for exactly two numbers, the program keeps accepting numbers until the user enters `q`.

**2. Operation validation**

I created an `ALLOWED_OPERATIONS` set containing the four supported operators. The input function keeps asking until a valid operation is supplied.

**3. Four arithmetic nodes**

I expanded the graph with four separate processing nodes:

- `add_node()` — Adds all numbers.
- `sub_node()` — Subtracts subsequent numbers from the first.
- `mul_node()` — Multiplies all numbers.
- `div_node()` — Divides the first number by each subsequent number.

**4. Conditional routing**

The router checks the selected operation and returns the corresponding node name.

**5. Shared output node**

Regardless of which arithmetic node executes, the graph eventually reaches the same `output_node()`. This node formats the expression and its answer.

### My exercise's graph architecture

```text
                    START
                       |
                       v
                    router
                       |
                 Conditional
              /      |      |      \
             v       v      v       v
           add      sub    mul      div
              \      |      |      /
               \     |      |     /
                v    v      v    v
                    output
                       |
                       v
                      END
```

### Example

**Input:**

```text
operation: *
number 1: 2
number 2: 3
number 3: 4
number 4: q
```

**Output:**

```text
2 * 3 * 4 = 24
```

### What changed architecturally?

Compared to Day 3, this is a pretty significant change:

1. **Conditional execution:** The graph no longer needs to execute every node in a fixed sequence.
2. **Routing logic:** A dedicated routing function decides which path to take.
3. **Branching workflows:** Different nodes can handle different responsibilities, depending on the input.
4. **Converging paths:** All arithmetic branches lead to the same output node.
5. **Reusable architecture:** Adding another operation mostly involves adding another processing node and updating the routing logic.

This is where LangGraph starts getting particularly interesting. Instead of simply connecting functions together, we can build workflows that make decisions about what happens next.

### Things to improve

There are a few edge cases I still need to handle:

- Prevent an empty list of numbers from reaching the calculator nodes.
- Handle division by zero.
- Support negative numbers in the input validator.
- Correct the `answer` type annotation: division produces a `float`, so declaring it as `int` isn't accurate.
- Handle unsupported operations in the routing function instead of allowing it to return `None`.

---

## Day 5 — Refining the Conditional Calculator

Today was entirely dedicated to an exercise. No new tutorial section this time.

I revisited my Day 4 calculator and expanded it into a more complete interactive program. The main idea was to combine conditional routing with dynamic input collection, input validation, and arithmetic operations that can handle multiple numbers.

### What I worked on

- **Dynamic input collection:** Instead of accepting exactly two numbers, the program keeps collecting numbers until the user enters `q`.
- **Input validation:** Added checks to prevent unsupported operations and non-integer inputs.
- **Four arithmetic operations:** Implemented addition, subtraction, multiplication, and division.
- **Conditional routing:** Used `add_conditional_edges()` to send execution to the appropriate arithmetic node based on the selected operation.
- **Shared output node:** All four operation nodes converge on the same `output_node()`, which formats the final expression and result.

### Graph architecture

The graph follows this structure:

```text
             START
                |
                v
              router
                |
          Conditional
       /      |      |      \
      v       v      v       v
    add      sub    mul      div
      \       |      |      /
       \      |      |     /
             output
                |
                v
               END
```
How it works
1. The program asks the user to select an operation.
2. It collects numbers until the user enters q.
3. The router examines the selected operation and chooses the corresponding node.
4. The selected node performs the calculation on the entire list of numbers.
5. The shared output node constructs the arithmetic expression and displays the answer.
Example:
```
operation: *
number 1: 2
number 2: 3
number 3: 4
number 4: q

2 * 3 * 4 = 24
```
What I learned
This exercise helped me understand how conditional routing can be used to build a more flexible workflow.

Instead of creating separate graphs for different operations, I can reuse the same graph structure and let the router determine which processing node should execute.

The interesting part is that all those different execution paths eventually converge on one shared output node.
Things to improve
- Handle empty number lists.
- Prevent division by zero.
- Support negative numbers in input validation.
- Change the answer type to accommodate floating-point division results.
- Add a fallback for unsupported routing operations.

---

## Day 6 — Building Loops and Iterative Workflows

Today I learned how to make a LangGraph workflow repeat itself instead of simply following a sequence of nodes and stopping.

The tutorial introduced looping through conditional edges. I then used that concept to build a number-guessing game where the graph repeatedly generates guesses, evaluates them, and adjusts its search range until it wins or runs out of attempts.

### What I learned

- **Loops:** A graph can execute the same node multiple times instead of following a strictly linear sequence.
- **Conditional routing:** A routing function can decide whether execution should continue looping or exit the graph.
- **State persistence:** Values modified by one iteration remain available to subsequent iterations.
- **Dynamic state updates:** A node can return only the fields it wants to update instead of returning the entire state.
- **Iterative problem-solving:** Multiple nodes can cooperate across repeated executions to gradually solve a problem.

### Tutorial implementation — A simple loop

The tutorial's example introduces a graph with two nodes:

- `greeting_node()` — Updates the user's name with a greeting and initializes a counter.
- `random_node()` — Generates a random number between 0 and 10, appends it to the numbers list, and increments the counter.

A conditional function called `should_loop()` determines whether the graph should execute `random_node()` again.

If the counter is less than 5, it returns `'loop'`. Otherwise, it returns `'exit'`.

### Graph architecture

```text
START
  |
  v
greeting
  |
  v
random <---------+
  |              |
  v              |
should_loop      |
  |              |
  +-- loop ------+
  |
  +-- exit --> END
```
The important thing here is that random_node can execute repeatedly without creating multiple copies of the same node.
My exercise — Building a Number Guessing Game
I decided to apply the looping concept to a more interesting problem: a number-guessing game.

Instead of simply generating random numbers a fixed number of times, I wanted the graph to keep guessing a hidden number, evaluate each guess, and adjust its search boundaries based on the result.

The game uses a range from 1 to 20 and allows a maximum of 7 attempts.
State structure
I created an AgentState containing:
Property	Type	Purpose
player_name	str	Player's name
number	int	Hidden number to guess
guesses	List[int]	Previously generated guesses
attempts	int	Number of attempts used
max_attempts	int	Maximum allowed attempts
lower_bound	int	Current lower search boundary
upper_bound	int	Current upper search boundary
won	bool	Whether the game has been won

How the graph works
I divided the game into five main nodes/functions:

1. setup_node() — Initialize the game

Initializes the game variables, creates an empty guesses list, sets the attempt limit to 7, defines the initial range (1–20), and generates the hidden number.

2. guess_node() — Generate a guess

Generates a random number within the current boundaries, avoiding numbers that have already been guessed.

The guess is appended to the guesses list, and the attempt counter is incremented.

3. hint_node() — Evaluate the guess

This is where the interesting logic happens.

The node compares the latest guess with the hidden number:
- If the guess is correct, it returns {'won': True}.
- If the maximum number of attempts has been reached, it returns {'won': False}.
- If the guess is too small, it increases the lower boundary.
- Otherwise, it decreases the upper boundary.
An interesting detail: this node returns dictionaries containing only the state fields that need updating, rather than returning the entire state.

4. router_node() — Decide what happens next

The router checks the game state and returns one of three possible routes:
- 'win' — The number has been guessed correctly.
- 'lose' — The maximum number of attempts has been reached.
- 'guess' — Another attempt is needed.
5. win_node() — Finish successfully

Sets the won flag to True before the graph terminates.
Graph architecture
```
              START
                 |
                 v
             setup_node
                 |
                 v
             guess_node <---------+
                 |                |
                 v                |
              hint_node           |
                 |                |
                 v                |
             router_node          |
                 |                |
          +------+------+         |
          |      |      |         |
          v      v      v         |
        win    lose    guess ------+
          |      |
          v      v
         END    END
```
What changed architecturally?
Compared to Day 5, this introduces another level of control over graph execution:
1. Loops instead of one-time execution: Nodes can be revisited whenever the routing logic decides another iteration is necessary.
2. Stateful iterations: Each guess modifies the shared state, allowing the next iteration to work with previous results.
3. Dynamic search boundaries: The graph narrows its search range after every unsuccessful guess.
4. Multiple termination conditions: The workflow can terminate because the game was won or because the attempt limit was reached.
5. Partial state updates: The hint_node() demonstrates that nodes can return only the state fields they need to update.
The graph is no longer just branching into different paths. It can repeatedly execute a workflow, evaluate its progress, and decide what to do next.

---

### Code

Check out all the code [HERE](https://github.com/base2ghost/learning-fastapi)