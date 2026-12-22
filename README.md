# intelligent_courier_sorting_and_parcel_forwarding
A Python-based parcel management system that uses graphs, BFS, and priority queues to manage distribution centres, find shortest delivery routes, prioritise EXPRESS parcels, control transportation capacity, and handle network disruptions through dynamic rerouting.

---

## Table of Contents

1. [Project Overview](#project-overview)
2. [Objectives](#objectives)
3. [Features](#features)
4. [Technologies and Concepts Used](#technologies-and-concepts-used)
5. [Requirements](#requirements)
6. [How to Run](#how-to-run)
7. [How the System Works](#how-the-system-works)
8. [Main Menu Guide](#main-menu-guide)
9. [Additional Options](#additional-options)
10. [Data Structures](#data-structures)
11. [Important Functions](#important-functions)
12. [Transportation Algorithm](#transportation-algorithm)
13. [Example Workflow](#example-workflow)
14. [Rules and Constraints](#rules-and-constraints)
15. [Limitations](#limitations)
16. [Possible Future Improvements](#possible-future-improvements)

---

## Project Overview

The system represents a delivery network as a **graph**. Each distribution centre is a vertex (node), and each transportation connection between two centres is an edge.

Parcels are registered at a source centre and assigned a destination. The program uses **Breadth-First Search (BFS)** to find a route containing the fewest connections, provided the route does not use unavailable links or unavailable intermediate centres.

Every centre maintains two separate queues:

- **EXPRESS** — processed before NORMAL parcels.
- **NORMAL** — processed after EXPRESS parcels.

During a transportation cycle, carts move parcels from one centre to the next centre on their route. The program checks the number of parcels allowed in a cart, the number of carts allowed at a centre, the receiving centre's available capacity, and the maximum combined parcel weight allowed on a transportation link during that cycle.

The system also tracks route changes when links or centre-capacity conditions affect a parcel's route.

## Objectives

- Create and manage a network of connected distribution centres.
- Register parcels with unique IDs, source centres, destinations, weights, and categories.
- Find routes with the minimum number of connections using BFS.
- Maintain separate EXPRESS and NORMAL queues at every centre.
- Give EXPRESS parcels priority while preserving queue order within each category.
- Control cart capacity and the number of carts operating from each centre.
- Enforce centre capacity and transportation-link weight limits.
- Temporarily disable and restore transportation links.
- Recalculate parcel routes when network conditions change.
- Display parcel locations, delivery status, queues, and rerouting history.

## Features

### 1. Distribution network management

- Add one or more distribution centres.
- Centre names are converted to uppercase.
- Duplicate centre names are rejected.
- Connect centres through undirected links.
- A centre cannot connect to itself or be connected to the same centre twice.
- Each newly created connection receives a maximum weight limit per transportation cycle.
- An administrator can set a maximum number of links per centre.

### 2. Parcel registration

Each parcel stores the following information:

| Field | Description |
|---|---|
| Parcel ID | Unique identifier for the parcel |
| Source | Centre where the parcel enters the network |
| Destination | Final delivery centre |
| Weight | Parcel weight in kilograms |
| Category | EXPRESS or NORMAL |
| Current centre | Centre where the parcel is currently located |
| Status | UNDELIVERED or DELIVERED |
| Route | Current route calculated by BFS |
| Reroute history | Record of previous and updated routes |
| Affected | Indicates whether the parcel has been rerouted |

The program validates parcel IDs, centre names, source and destination, parcel weight, and category before registering a parcel.

### 3. Shortest route calculation

The `bfs()` function uses Breadth-First Search to find a route with the fewest links between the source and destination.

It avoids:
- Transportation links marked unavailable.
- Unavailable intermediate centres.

The destination centre is allowed even if it is marked unavailable. If no valid route is found, the function returns an empty list.

### 4. Priority-based queues

Every centre has two independent queues:

1. EXPRESS queue
2. NORMAL queue

The transportation process checks EXPRESS parcels first and then NORMAL parcels. Parcels within each category are considered in their existing queue order (FIFO).

### 5. Capacity and transportation controls

The system applies these limits:

- Maximum parcels carried in one cart trip.
- Maximum carts allowed to operate from each centre in one transportation cycle.
- Maximum number of parcels held at a centre.
- Maximum combined parcel weight transported over a link in one cycle.

A centre's initial capacity is set to **5 parcels** when its queue is created.

### 6. Link management and rerouting

A connected link can be marked unavailable or restored. When its availability changes, the program recalculates routes for undelivered parcels and records route changes in their rerouting history.

### 7. Tracking and reports

The program can display:
- The complete distribution network and centre status.
- A parcel's current route and number of connections.
- EXPRESS and NORMAL queues at a centre.
- Parcel details at a centre.
- Delivered parcels for a destination centre.
- Undelivered parcels at a centre.
- Parcels affected by a specified centre or link.
- Previous routes, new routes, and reasons for rerouting.
- Transportation-cycle summaries and link-weight utilisation.

---

## Technologies and Concepts Used

| Technology / Concept | Purpose |
|---|---|
| Python | Main programming language |
| Dictionaries | Store graph connections, parcel records, queues, and capacity information |
| Lists | Store centres, parcels, queues, unavailable links, and route history |
| Graph | Represent the distribution network |
| Breadth-First Search (BFS) | Find a route with the fewest connections |
| Queue (FIFO) | Organise parcels waiting at each centre |
| Functions | Divide the program into manageable operations |
| Loops and conditional statements | Handle menus, validation, searching, and transportation |
| `match-case` | Process main-menu and submenu selections |

No third-party Python package is required.

## Requirements

- Python **3.10 or later**, because the program uses `match-case`.
- A terminal, command prompt, or Python IDE.
- The `PROJECT_FINAL.py` source file.

## How to Run

1. Install Python 3.10 or later.
2. Save `PROJECT_FINAL.py` on your computer.
3. Open a terminal or command prompt in the folder containing the file.
4. Run:

```bash
python PROJECT_FINAL.py
```

If your system uses `python3` to launch Python, run:

```bash
python3 PROJECT_FINAL.py
```

The main menu will appear. Enter the number corresponding to the operation you want to perform.

---

## How the System Works

### Step 1: Create distribution centres

Choose **1. Add distribution centres**.

Enter the number of centres and their names. For each newly added centre, specify how many connections it should have and enter the names of existing centres to connect to.

For every new connection, enter its maximum weight limit per transportation cycle.

Connections are undirected: if A is connected to B, B is also connected to A.

When a centre is created, the program also creates its EXPRESS and NORMAL queues, sets its initial capacity to 5, and sets its current load to 0.

### Step 2: Configure cart capacity

Open **11. Additional options → 2. Configure cart capacity**.

Enter the maximum number of parcels that one cart can carry in a trip. Parcel registration and transportation are blocked until this value is greater than zero.

### Step 3: Register parcels

Choose **2. Add a parcel**.

Enter:
- A unique parcel ID.
- A valid source centre.
- A valid destination centre.
- The parcel's weight.
- The category: EXPRESS or NORMAL.

The parcel is added to the relevant queue at its source centre. Its initial route is calculated using BFS.

### Step 4: Check routes and queues

Use the display options to inspect the network, parcel route, queues, and parcel status.

### Step 5: Transport parcels

Choose **10. Transport parcels**.

The program processes parcels from each centre, considering EXPRESS before NORMAL. It checks the next centre on each parcel's current shortest route and applies the transportation limits.

A parcel moves by **at most one centre per call** to the transport operation. If it reaches its destination, its status changes to DELIVERED. Otherwise, it is added to the appropriate queue at the receiving centre.

Run the transport operation again to continue moving parcels through the network.

### Step 6: Manage disruptions

Open **11. Additional options → 4. Manage transportation links**.

You can mark a connection unavailable or restore it. The program then updates routes for undelivered parcels and stores changes in their rerouting history.

---

## Main Menu Guide

| Option | Operation | Description |
|---:|---|---|
| 1 | Add distribution centres | Create centres and their transportation connections |
| 2 | Add a parcel | Register a parcel in the network |
| 3 | Display distribution network | Show connections, centre load, capacity, and availability |
| 4 | Display parcel route | Show the current route and number of connections for a parcel |
| 5 | Display centre queues | Show EXPRESS and NORMAL queues at a selected centre |
| 6 | Display delivered parcels | Show parcels delivered to a selected destination centre |
| 7 | Display undelivered parcels | Show undelivered parcels currently at a selected centre |
| 8 | Display affected parcels | Find rerouted parcels associated with a centre or link |
| 9 | Display rerouting information | Show previous routes, new routes, and rerouting reasons |
| 10 | Transport parcels | Run one transportation cycle |
| 11 | Additional options | Open configuration, administrator, and link-management features |
| 12 | Exit | End the program |

## Additional Options

| Option | Operation | Description |
|---:|---|---|
| 1 | Display parcel information | Show full information about undelivered parcels currently at a selected centre |
| 2 | Configure cart capacity | Set the maximum parcels per cart trip |
| 3 | Administrator option | Set cart and link limits |
| 4 | Manage transportation links | Make a link unavailable or restore it |
| 5 | Return to main menu | Go back to the main menu |

### Administrator menu

| Option | Operation | Description |
|---:|---|---|
| 1 | Set maximum carts per centre at a time | Set the number of carts that can operate from each centre in one cycle |
| 2 | Set maximum links per centre | Set the maximum number of connections a centre may have |
| 3 | Return to main menu | Exit the administrator menu |

The initial maximum carts per centre is **1**. The maximum links setting starts at **0**, which means no administrator-defined link-count limit is applied until one is configured.

---

## Data Structures

### 1. `graph`

An adjacency-list representation of the distribution network.

```python
graph = {
    'A': ['B', 'C'],
    'B': ['A'],
    'C': ['A']
}
```

Each dictionary key is a centre, and its list contains the centres directly connected to it. The example is illustrative; actual values are entered by the user.

### 2. `parcels`

A list containing dictionaries. Each dictionary stores the details and current state of one parcel.

### 3. `centreQueues`

A dictionary containing two lists for every centre:

```python
centreQueues = {
    'A': {
        'EXPRESS': [],
        'NORMAL': []
    }
}
```

### 4. `centreCapacity` and `currentLoad`

- `centreCapacity` stores the maximum number of parcels allowed at each centre.
- `currentLoad` stores the number of parcels currently present at each centre.

### 5. `unavailableCentres` and `unavailableLinks`

These lists record centres and connections that are temporarily unavailable.

### 6. `routeWeightLimits`

Stores the maximum weight that can be transported over each connection during one transportation cycle. The `linkkey()` function creates a consistent key for a pair of connected centres, regardless of the order in which their names are supplied.

### 7. Rerouting history

Each parcel has a `rerouteHistory` list. When its route changes, the program records the old route, new route, and reason.

---

## Important Functions

| Function | Purpose |
|---|---|
| `get_text()` | Accepts non-empty text input |
| `get_int()` | Accepts a valid integer and optionally checks its minimum value |
| `get_float()` | Accepts a valid non-negative decimal input and optionally checks its minimum value |
| `linkkey(a, b)` | Creates a consistent key for a connection |
| `addcentre()` | Adds distribution centres and establishes connections |
| `createqueues()` | Creates EXPRESS and NORMAL queues for each centre |
| `dspcentre()` | Displays the distribution network and centre/link status |
| `administrator()` | Configures maximum carts and links per centre |
| `configurecart()` | Sets the maximum number of parcels per cart trip |
| `checkcapacity()` | Updates centre availability based on current load |
| `addparcel()` | Validates and registers a new parcel |
| `bfs(source, destination)` | Finds a route with the fewest connections |
| `updateroutes()` | Recalculates routes and records route changes |
| `dsproute()` | Displays the current route of a parcel |
| `dspparcel()` | Displays undelivered parcel information at a centre |
| `dspqueue()` | Displays EXPRESS and NORMAL queues |
| `dspdelivered()` | Displays delivered parcels for a destination |
| `dspunkt()` | Displays undelivered parcels at a centre |
| `dspaffected()` | Displays affected parcels related to a centre or link |
| `dspreroute()` | Displays rerouting history |
| `managelinks()` | Makes transportation links unavailable or restores them |
| `transportparcel()` | Runs the parcel transportation process |

---

## Transportation Algorithm

The `transportparcel()` function is the central processing function of the project.

### Step-by-step working

1. Check whether cart capacity has been configured and whether parcels are available.
2. Recalculate routes for undelivered parcels.
3. Initialise the number of carts used at every centre and the weight already transported on each link for this cycle.
4. Copy the queues at the beginning of the cycle. This starting snapshot is used to decide which parcels can be considered during the current cycle.
5. Visit each distribution centre.
6. Check whether the centre has reached its allowed number of carts.
7. Search the starting EXPRESS queue first, then the starting NORMAL queue, for a parcel that has not already moved in this cycle.
8. Calculate the parcel's current route using BFS and identify its next centre.
9. Check receiving-centre capacity, where applicable, and the remaining weight allowance on the link.
10. Select parcels travelling to the same next centre, giving EXPRESS parcels priority over NORMAL parcels.
11. Ensure that the cart does not exceed the configured parcel limit, the receiving centre's available capacity, or the link's remaining weight limit.
12. Start a cart and display its source, next centre, parcel count, and total weight.
13. Remove selected parcels from the source queues and update the source centre's load.
14. Move each parcel to the next centre. If that centre is its destination, mark the parcel as DELIVERED. Otherwise, add it to the corresponding queue at the receiving centre.
15. Update centre availability and recalculate routes after processing.
16. Display the transportation summary, cart usage, parcels moved, link-weight utilisation, and current parcel locations.

### Important transportation behaviour

- EXPRESS parcels are considered before NORMAL parcels.
- FIFO order is maintained within each category's queue.
- A parcel can move only one centre during one invocation of `transportparcel()`.
- Parcels arriving at a centre during a cycle are not added to that cycle's starting queue snapshot; they are therefore not forwarded again in the same invocation.
- The link weight used by all carts in a cycle is accumulated, so multiple carts cannot independently exceed the same link's total cycle limit.
- A destination centre is allowed to receive a parcel even if it is marked unavailable; the receiving-capacity check is applied to intermediate centres, not the destination.

## Example Workflow

The following is an illustrative workflow. The centre names, parcel IDs, weights, and limits are examples only.

1. Add centres named `A`, `B`, and `C`.
2. Connect `A` to `B` and `B` to `C`.
3. Enter a maximum weight per cycle for each connection.
4. Configure the maximum parcels per cart.
5. Set administrator limits if required.
6. Add a parcel with source `A` and destination `C`.
7. Select the parcel's category as EXPRESS or NORMAL.
8. Display its route. If both links are available, BFS can return `A → B → C`.
9. Run **Transport parcels** once. The parcel can move from `A` to `B`.
10. Run **Transport parcels** again. The parcel can move from `B` to `C` and be marked DELIVERED.
11. Use **Display delivered parcels** and select `C` to view the delivered parcel.

---

## Rules and Constraints

- Centre names and parcel IDs are converted to uppercase.
- Empty text inputs are not accepted.
- Integer inputs must be whole numbers and satisfy the specified minimum.
- Weight must be greater than zero when registering a parcel.
- Parcel IDs must be unique.
- Source and destination must be existing centres and cannot be the same.
- A parcel cannot be added when its source centre is unavailable or full.
- A parcel category must be either `EXPRESS` or `NORMAL`.
- Cart capacity must be configured before adding or transporting parcels.
- A centre cannot connect to itself, and duplicate connections are rejected.
- A link must exist before it can be made unavailable or restored.
- Routes are recalculated using the currently available network.
- The program stores its data in memory while it is running.

## Limitations

- **No permanent storage:** Centres, parcels, queues, and delivery history are held in memory. They are lost when the program exits.
- **Fixed centre capacity:** Each centre is initially assigned a capacity of 5. The current menu does not provide an option to change this capacity.
- **No live map or distance data:** BFS minimises the number of connections, not physical distance, travel time, or fuel cost.
- **Single-process simulation:** The program simulates transportation; it does not connect to real carts, vehicles, tracking devices, or external delivery services.
- **No automatic time scheduling:** Transportation cycles are started manually through the menu.
- **Simplified route selection:** BFS considers link and centre availability, while parcel weight and transportation limits are checked during transportation.

## Possible Future Improvements

- Save and load centre and parcel information using files or a database.
- Allow administrators to configure the capacity of each centre.
- Add distances or travel times to links and support weighted shortest-path algorithms.
- Add estimated delivery time and parcel tracking history.
- Generate downloadable delivery and transportation reports.
- Add a graphical user interface.
- Support automatic transportation scheduling.
- Add stronger input validation and recovery from unexpected errors.

---

## Conclusion

The Distribution Centre and Parcel Management System demonstrates how core Data Structures and Algorithms concepts can be applied to a practical logistics problem. It combines graph representation, BFS-based route calculation, queue-based priority processing, and capacity management to simulate parcel movement through a connected distribution network.

The project demonstrates how a parcel can be registered, routed, prioritised, transported, tracked, and rerouted when a transportation link becomes unavailable.
