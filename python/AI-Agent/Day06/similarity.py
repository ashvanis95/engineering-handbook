import numpy as np

def cosine_similarity(vector1 , vector2):
    v1 = np.array(vector1)
    v2 = np.array(vector2)
    dot_product = np.dot(v1,v2)
    norm_v1 = np.linalg.norm(v1)
    norm_v2 = np.linalg.norm(v2)
    return dot_product / (norm_v1 * norm_v2)
        