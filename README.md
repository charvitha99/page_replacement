# Interactive Operating System Algorithm Simulator

## 1. Project Overview

The **Interactive Operating System Algorithm Simulator** is a web-based educational application designed to help students understand important Operating System concepts through interactive simulations and visualizations.

The project focuses on two major Operating System concepts:

1. Page Replacement Algorithms
2. Disk Scheduling Algorithms

Users can enter their own inputs, execute different algorithms, observe their step-by-step working, and compare their performance.

## 2. Problem Statement

Understanding Operating System algorithms through theoretical explanations alone can be difficult for students. Concepts such as memory page replacement and disk scheduling involve multiple operations that are not easy to visualize.

Students often struggle to understand how pages are replaced in memory, how disk requests are scheduled, and how different algorithms affect system performance.

To address this problem, we developed an interactive web-based simulator that demonstrates these algorithms visually and provides performance comparisons.

## 3. Objectives

- To simplify the learning of Operating System algorithms.
- To demonstrate Page Replacement algorithms through visual simulations.
- To demonstrate Disk Scheduling algorithms through graphical representations.
- To calculate and compare algorithm performance.
- To provide a user-friendly learning environment.
- To help students understand the practical working of Operating System concepts.

## 4. Project Modules

### Module 1: Page Replacement Simulator

This module demonstrates how an Operating System manages memory pages when the available memory frames are limited.

**Implemented Algorithms:**

**1. FIFO (First In First Out)**
- Replaces the page that entered memory first.
- Works based on the order of page arrival.

**2. LRU (Least Recently Used)**
- Replaces the page that has not been used for the longest time.
- Uses past page usage to make replacement decisions.

**3. Optimal Page Replacement**
- Replaces the page that will be used farthest in the future.
- Produces the minimum possible page faults for a given reference string.

**Inputs:**
- Page Reference String
- Number of Memory Frames
- Page Replacement Algorithm

**Outputs:**
- Memory Frame Visualization
- Page Hits
- Page Faults
- Hit Rate
- Fault Rate
- Step-by-Step Execution

### Module 2: Disk Scheduling Simulator

This module demonstrates how an Operating System handles multiple disk access requests efficiently.

**Implemented Algorithms:**

**1. FCFS (First Come First Serve)**
- Processes disk requests in the order they arrive.
- Simple and easy to implement.

**2. SSTF (Shortest Seek Time First)**
- Selects the disk request closest to the current disk head position.
- Helps reduce disk head movement.

**3. SCAN (Elevator Algorithm)**
- Moves the disk head in one direction and services requests along the way.
- Reverses direction after reaching the disk boundary.

**Inputs:**
- Disk Request Queue
- Initial Disk Head Position
- Minimum and Maximum Cylinder
- Initial Head Direction
- Disk Scheduling Algorithm

**Outputs:**
- Request Servicing Order
- Disk Head Movement Visualization
- Total Seek Distance
- Average Seek Distance
- Step-by-Step Execution

### Module 3: Dashboard

The dashboard provides a central interface to access the different project modules.

Features:
- Access to Page Replacement Simulator.
- Access to Disk Scheduling Simulator.
- Overview of available algorithms.
- Recent simulation information.

### Module 4: Performance Comparison

This module helps users compare the performance of different algorithms using the same input.

**Page Replacement Comparison:**
- Page Hits
- Page Faults
- Hit Rate
- Fault Rate

**Disk Scheduling Comparison:**
- Total Seek Distance
- Average Seek Distance

It helps users understand which algorithm performs better for a particular input.

## 5. Technologies Used

The application is developed as a web-based project.

The exact implementation technologies depend on the project's source code.

- **Frontend:** Web-based user interface
- **Application Platform:** Base44
- **Core Logic:** Page Replacement and Disk Scheduling algorithms
- **Visualization:** Interactive simulation and graphical representations

## 6. How the Project Works

1. Open the application dashboard.
2. Select either Page Replacement or Disk Scheduling.
3. Enter the required input values.
4. Select the algorithm to simulate.
5. Run the simulation.
6. Observe the algorithm's execution step by step.
7. View the calculated performance metrics.
8. Compare the results of different algorithms.

## 7. Performance Metrics

| Metric | Description |
|---|---|
| Page Hit | Requested page is already available in memory. |
| Page Fault | Requested page is not available in memory. |
| Hit Rate | Percentage of requests resulting in page hits. |
| Fault Rate | Percentage of requests resulting in page faults. |
| Seek Distance | Distance travelled by the disk head for a movement. |
| Total Seek Distance | Total distance travelled by the disk head. |
| Average Seek Distance | Total seek distance divided by the number of requests. |

## 8. Advantages

- Makes Operating System concepts easier to understand.
- Provides interactive learning.
- Shows algorithm execution step by step.
- Helps compare different algorithms.
- Reduces dependence on theoretical learning alone.
- Provides visual representation of complex operations.

## 9. Limitations

- The simulator demonstrates selected algorithms rather than controlling actual computer hardware.
- Optimal Page Replacement requires future reference information.
- SSTF may cause starvation for requests that are far from the current disk head.
- Simulation results depend on the input values provided by the user.

## 10. Future Enhancements

- Add more Page Replacement algorithms such as LFU and Second Chance.
- Add more Disk Scheduling algorithms such as C-SCAN and LOOK.
- Include advanced performance analysis.
- Improve simulation animations.
- Add user accounts and cloud-based simulation history.
- Introduce quizzes and practice exercises for students.

## 11. Live Project

**Project URL:** https://keen-core-compute-lab.base44.app/

## 12. Conclusion

The Interactive Operating System Algorithm Simulator provides a practical way to learn and understand important Operating System concepts