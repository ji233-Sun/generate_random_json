#!/usr/bin/env python3
import json
import random
import string
import argparse
from typing import Dict, Any


def generate_random_key() -> str:
    """Generate a random key."""
    prefix = random.choice(['key_', 'field_', 'param_', 'attr_', 'prop_'])
    length = random.randint(3, 10)
    chars = string.ascii_lowercase + string.digits
    suffix = ''.join(random.choice(chars) for _ in range(length))
    return prefix + suffix


def generate_random_value() -> Any:
    """Generate a random value of various types."""
    value_type = random.choice(['string', 'number', 'boolean', 'null'])
    
    if value_type == 'string':
        length = random.randint(5, 20)
        chars = string.ascii_letters + string.digits + ' _-'
        return ''.join(random.choice(chars) for _ in range(length))
    elif value_type == 'number':
        return random.randint(-1000, 1000)
    elif value_type == 'boolean':
        return random.choice([True, False])
    else:
        return None


def generate_random_json(num_pairs: int, seed: int = None) -> Dict[str, Any]:
    """Generate a random JSON object with specified number of key-value pairs.
    
    Args:
        num_pairs: Number of key-value pairs to generate
        seed: Optional random seed for reproducible results
    """
    if seed is not None:
        random.seed(seed)
    
    result = {}
    used_keys = set()
    
    for _ in range(num_pairs):
        # 生成唯一的键，避免重复
        key = generate_random_key()
        while key in used_keys:
            key = generate_random_key()
        
        used_keys.add(key)
        value = generate_random_value()
        result[key] = value
    
    return result


def main():
    parser = argparse.ArgumentParser(description='Generate a random JSON file with specified number of key-value pairs')
    parser.add_argument('num_pairs', type=int, help='Number of key-value pairs to generate')
    parser.add_argument('-o', '--output', default='random.json', help='Output file name (default: random.json)')
    parser.add_argument('-s', '--seed', type=int, help='Random seed for reproducible results')
    
    args = parser.parse_args()
    
    if args.num_pairs <= 0:
        print("Error: Number of pairs must be positive")
        return
    
    # Generate random JSON
    random_data = generate_random_json(args.num_pairs, args.seed)
    
    # Write to file in single line format
    with open(args.output, 'w') as f:
        json.dump(random_data, f, separators=(',', ':'))
    
    seed_info = f" (seed: {args.seed})" if args.seed is not None else ""
    print(f"Generated JSON with {args.num_pairs} key-value pairs in {args.output}{seed_info}")


if __name__ == '__main__':
    main()