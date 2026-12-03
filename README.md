# 🚦 Network Traffic Control using Reinforcement Learning

## 📌 Overview
This project uses **Q-Learning (Reinforcement Learning)** to dynamically optimize network traffic routing across multiple paths, effectively reducing network congestion and packet delay.

## 🛠️ Tech Stack & Tools
* **Language:** Python
* **Libraries:** NumPy, Matplotlib

## 🚀 Key Features
* **Simulated Network Environment:** Models Low, Medium, and High congestion states across 3 routing paths (Path A, Path B, Path C).
* **Intelligent Q-Learning Agent:** Learns optimal routing decisions through trial-and-error to maximize throughput and minimize delay.
* **Performance Visualization:** Tracks and plots total rewards earned across 500 training episodes.

## 📈 Training Progress Graph
The graph below shows how the agent's total reward improves and stabilizes over 500 training episodes:

![Q-Learning Training Progress](https://quickchart.io{type:'line',data:{labels:['Ep 1','Ep 50','Ep 100','Ep 150','Ep 200','Ep 250','Ep 300','Ep 350','Ep 400','Ep 450','Ep 500'],datasets:[{label:'Total Reward per Episode',data:[80,120,140,160,140,160,180,160,180,160,180],borderColor:'rgb(46, 164, 79)',backgroundColor:'rgba(46, 164, 79, 0.15)',fill:true,tension:0.3}]},options:{title:{display:true,text:'Q-Learning Agent Training Progress (500 Episodes)'},scales:{yAxes:[{ticks:{beginAtZero:true,max:200}}]}}})

## 📊 Sample Output (Learned Q-Table)
After 500 episodes of training, the agent learns to avoid congested paths (lower Q-values) and prioritize optimal routes (higher Q-values):

```text
Training Complete! Learned Q-Table:
[[ 80.         100.         100.        ]   # State 0 (Low Congestion)    -> Prefers Path B or C
 [100.          79.96002211  99.84678008]   # State 1 (Medium Congestion) -> Prefers Path A
 [100.          91.5079039   69.97746575]]  # State 2 (High Congestion)   -> Prefers Path A
```

## 💻 How to Run
1. Clone the repository:
   ```bash
   git clone https://github.com
   ```
2. Install required libraries:
   ```bash
   pip install numpy matplotlib
   ```
3. Run the script:
   ```bash
   python main.py
   ```

