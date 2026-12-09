import numpy as np

data = np.load("extracted/embeddings.npz")

vectors = data["embeddings"]

print("Shape:", vectors.shape)
print("First vector:", vectors[0])
print("Vector length:", np.linalg.norm(vectors[0]))

#================Esto Hunu Paryo=====================
# Shape: (1000, 384) #384 dimension of the embedding vector aba 1000 tah chunks ho kam huna payo
# First vector: [ 0.021 ... ]
# Vector length: 1.0 around