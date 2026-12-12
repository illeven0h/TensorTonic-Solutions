import jax
import jax.numpy as jnp

def weighted_histogram(counts: jax.Array, indices: jax.Array, weights: jax.Array) -> jax.Array:
    counts = counts.astype(jnp.float32)
    weights = weights.astype(jnp.float32)

    valid = (indices >= 0)&(indices < counts.shape[0])
    
    safe_indices = jnp.where(valid, indices, 0)
    safe_weights = jnp.where(valid, weights, 0)

    return counts.at[safe_indices].add(safe_weights)
