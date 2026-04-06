# HPC Data Structure Optimization Demo
## Overview
this project demonstrates cache aware optimization techniques using Python.
## Objective
Compare Performance between python lists and Numpy Arrays.
## Key insights
Memory locality and vectorization improve performance.
## Approach
Naive Approach
- Uses a loop to iterate through elements
- Memory is not contigous.
- high overhead due to python interpreter.
Optimized Approach (NumPy)
- Uses vectorized operations.
- Stores data in contiguous memory.
- Utilizes low level optimized C implementations 
## Key Learnings
-Memory layout significantly affects performance.
- Vectorization reduces computational overhead.
- python can achieve near HPC performance using optimized libraries.
- Cache aware optimization is critical for scalable systems.
## Future Enhancements
- implement parallel processing (multithreading/multiprocessing).
- Extend to GPU-based computation (CUDA/OpenCI)
- Compare additional data structures.
- Analyze memory usage.
