# Google-mock-internship-phase-2
This repository contains all deliverables for  **Phase-2**  of the Google Mock Internship Program.  
The project consists of  **4 tasks (2 Medium, 2 Hard)**  that demonstrate skills across:

-   **PyTorch tensor operations**
    
-   **Relational database design + SQL analytics**
    
-   **Neural network training (from scratch in PyTorch)**
    
-   **Custom Dataset pipelines + inference workflows**
    

Each task follows a structured notebook format with Markdown explanations, clean code, and output visualizations.

----------

# **📂 Repository Structure**

```
📦 Google-mock-internship-phase-2
├─ .DS_Store
├─ README.md
├─ requirements.txt
├─ task-2
│  ├─ data
│  │  ├─ activity_logs.csv
│  │  ├─ creation.py
│  │  ├─ events.csv
│  │  └─ users.csv
│  ├─ schema_and_queries.sql
│  └─ sql_python_analysis.ipynb
├─ task-3
│  ├─ data
│  │  └─ MNIST
│  │     └─ raw
│  │        ├─ t10k-images-idx3-ubyte
│  │        ├─ t10k-images-idx3-ubyte.gz
│  │        ├─ t10k-labels-idx1-ubyte
│  │        ├─ t10k-labels-idx1-ubyte.gz
│  │        ├─ train-images-idx3-ubyte
│  │        ├─ train-images-idx3-ubyte.gz
│  │        ├─ train-labels-idx1-ubyte
│  │        └─ train-labels-idx1-ubyte.gz
│  ├─ model_weights.pth
│  └─ pytorch_classification_training.ipynb
├─ task-4
│  ├─ MNIST
│  ├─ custom_dataset_inference.ipynb
│  ├─ images
│  └─ labels.csv
└─ task1-pytorch-tensors.ipynb
```

----------

# **Task 1 — PyTorch Tensor Operations & Broadcasting (Medium)**

### **Objective**

This notebook introduces foundational PyTorch concepts necessary for deep learning:

-   Create tensors of different dimensions (scalar → 4D)
    
-   Use creation functions (`zeros`,  `ones`,  `arange`,  `rand`,  `randn`,  `linspace`)
    
-   Perform element-wise operations and comparisons
    
-   Execute matrix multiplication using  `matmul`  and  `@`
    
-   Reshape tensors with:
    
    -   `view`
        
    -   `reshape`
        
    -   `squeeze`
        
    -   `unsqueeze`
        
-   Understand  **broadcasting**  through three step-by-step examples
    
-   Verify  **CPU/GPU device availability**  and move tensors accordingly
    

### **What the Notebook Includes**

-   Full Markdown explanations before every concept
    
-   Printed shapes and sample outputs
    
-   Broadcasting examples such as:
    
    -   Vector + Scalar
        
    -   Column Vector + Row Vector → Matrix
        
    -   Batch + Bias addition
        

### **Deliverable**

➡️  **task1_pytorch_tensors.ipynb**

This file includes all code + markdown as structured in the specification.

----------

# **Task 2 — SQL + Python Combined Data Handling (Medium)**

### **Part A — SQL Schema & Queries**

A full relational schema is designed with:

### **Tables**

1.  **Users**
    
2.  **Events**
    
3.  **ActivityLogs**
    

Includes  **primary keys**,  **foreign keys**, and normalized relationships.

### **Required SQL Queries Completed (8 Total)**

-   **2 JOIN queries**
    
-   **1 GROUP BY + aggregate**
    
-   **1 subquery**
    
-   **1 conditional query (CASE)**
    
-   **1 window function**
    
-   **2 advanced queries**  (top activities, users without logs)
    

All SQL is stored in:

➡️  **schema_and_queries.sql**

----------

### **Part B — Python + Pandas + Visualization**

A full analytics notebook performs:

### **1. Loading CSV data**

-   users.csv
    
-   events.csv
    
-   activity_logs.csv
    

### **2. Handling missing values**

-   Median/mode imputation
    
-   Column-wise null inspection
    

### **3. Merging tables (JOIN equivalents)**

-   `merge()`  with different join types
    
-   Combined dataset for analysis
    

### **4. Insights using Pandas + NumPy**

Examples include:

-   Average activity duration per event
    
-   Most active users
    
-   Category-wise distribution (%)
    

### **5. Visualizations (Matplotlib Only)**

-   Histograms (duration distribution)
    
-   Bar charts (activity count by category)
    

### **Deliverable**

➡️  **sql_python_analysis.ipynb**

----------

# **Task 3 — Build & Train a Neural Network in PyTorch (Hard)**

### **Dataset**

MNIST (via  `torchvision.datasets`)

### **Neural Network Architecture**

`Flatten
→ Linear(784 → 128) → ReLU
→ Linear(128 → 64) → ReLU
→ Linear(64 → 10)` 

### **Training Pipeline**

The notebook implements the  **complete training loop**:

-   Forward pass
    
-   Loss calculation (`CrossEntropyLoss`)
    
-   Backpropagation (`loss.backward()`)
    
-   Optimizer step (Adam)
    
-   Epoch-level accuracy logging
    
-   GPU support for faster training
    

### **Saving Model**

Trained weights saved as:

➡️  **model_weights.pth**

### **Deliverable**

➡️  **pytorch_classification_training.ipynb**

----------

# **Task 4 — Custom Dataset + DataLoader + Inference Pipeline (Hard)**

This notebook simulates a real production-style image inference workflow.

### **Steps Completed**

### **1. Custom Dataset Class**

-   Loads images from  `/images`  folder
    
-   Loads labels from  `labels.csv`
    
-   Converts images using transforms:
    
    -   `Resize(28, 28)`
        
    -   `ToTensor()`
        

### **2. Custom DataLoader**

-   `batch_size = 32`
    
-   `shuffle = True`
    

### **3. Visualization**

-   Display 16 images in a 4×4 grid
    
-   Convert CHW → HWC for matplotlib
    

### **4. Load Trained Model**

-   Load architecture
    
-   Restore weights from Task 3
    
-   Set model to evaluation mode
    

### **5. Inference**

-   Forward pass on custom dataset images
    
-   Extract predicted class using  `argmax`
    
-   Display predictions per image
    

### **Deliverables**

➡️  **custom_dataset_inference.ipynb**  
➡️  `/images`  folder +  `labels.csv`

----------

# **Skills Demonstrated**

### **PyTorch**

-   Tensor manipulation
    
-   Broadcasting
    
-   Building networks with  `nn.Module`
    
-   Training loops
    
-   GPU acceleration
    
-   Saving/loading model weights
    

### **Data Engineering & SQL**

-   Relational schema design
    
-   JOIN, GROUP BY, subquery, window functions
    
-   SQL + Python integrated workflows
    

### **Data Analysis**

-   Pandas + NumPy insights
    
-   Data cleaning
    
-   Visualization with matplotlib
    

### **Deep Learning Pipelines**

-   Custom dataset loading
    
-   DataLoader batching
    
-   Image preprocessing
    
-   Inference pipeline with visualization
    

----------

# **Final Summary**

This Phase-2 project showcases a complete mini-internship workflow:

-   **Foundations**  → Tensor operations & broadcasting
    
-   **Data Engineering**  → SQL + Pandas analytics
    
-   **Modeling**  → Neural network training from scratch
    
-   **Production ML**  → Custom dataset + inference system
    

The repository is structured to reflect real-world best practices and prepares for more advanced deep learning and data engineering tasks in industry.
