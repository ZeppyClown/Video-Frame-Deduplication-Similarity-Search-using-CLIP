"""
Utility functions for the video similarity project.
"""

import os
import json
from pathlib import Path
from typing import List, Dict, Any
import logging


def setup_logging(log_level: str = "INFO"):
    """
    Set up logging configuration.
    
    Args:
        log_level: Logging level (DEBUG, INFO, WARNING, ERROR)
    """
    logging.basicConfig(
        level=getattr(logging, log_level.upper()),
        format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
        datefmt='%Y-%m-%d %H:%M:%S'
    )


def create_project_dirs(base_dir: str):
    """
    Create all necessary project directories.
    
    Args:
        base_dir: Base project directory
    """
    dirs = [
        "data/videos",
        "data/frames", 
        "data/frames_unique",
        "data/embeddings",
        "data/indexes",
        "data/clusters",
        "logs"
    ]
    
    for dir_path in dirs:
        full_path = os.path.join(base_dir, dir_path)
        Path(full_path).mkdir(parents=True, exist_ok=True)
        print(f"Created directory: {full_path}")


def load_config(config_path: str) -> Dict[str, Any]:
    """
    Load configuration from JSON file.
    
    Args:
        config_path: Path to configuration file
    
    Returns:
        Configuration dictionary
    """
    with open(config_path, 'r') as f:
        return json.load(f)


def save_config(config: Dict[str, Any], config_path: str):
    """
    Save configuration to JSON file.
    
    Args:
        config: Configuration dictionary
        config_path: Path to save configuration
    """
    with open(config_path, 'w') as f:
        json.dump(config, f, indent=2)


def get_video_files(directory: str) -> List[str]:
    """
    Get list of video files in a directory.
    
    Args:
        directory: Directory to search
    
    Returns:
        List of video file paths
    """
    video_extensions = {'.mp4', '.avi', '.mov', '.mkv', '.wmv', '.flv', '.webm'}
    video_files = []
    
    for filename in os.listdir(directory):
        if Path(filename).suffix.lower() in video_extensions:
            video_files.append(os.path.join(directory, filename))
    
    return sorted(video_files)


def get_image_files(directory: str) -> List[str]:
    """
    Get list of image files in a directory.
    
    Args:
        directory: Directory to search
    
    Returns:
        List of image file paths
    """
    image_extensions = {'.jpg', '.jpeg', '.png', '.bmp', '.tiff', '.webp'}
    image_files = []
    
    for filename in os.listdir(directory):
        if Path(filename).suffix.lower() in image_extensions:
            image_files.append(os.path.join(directory, filename))
    
    return sorted(image_files)


def format_file_size(size_bytes: int) -> str:
    """
    Format file size in human readable format.
    
    Args:
        size_bytes: Size in bytes
    
    Returns:
        Formatted size string
    """
    if size_bytes == 0:
        return "0 B"
    
    units = ['B', 'KB', 'MB', 'GB', 'TB']
    unit_index = 0
    size = float(size_bytes)
    
    while size >= 1024.0 and unit_index < len(units) - 1:
        size /= 1024.0
        unit_index += 1
    
    return f"{size:.1f} {units[unit_index]}"


def get_directory_stats(directory: str) -> Dict[str, Any]:
    """
    Get statistics about a directory.
    
    Args:
        directory: Directory path
    
    Returns:
        Dictionary with directory statistics
    """
    if not os.path.exists(directory):
        return {"exists": False}
    
    total_files = 0
    total_size = 0
    file_types = {}
    
    for root, dirs, files in os.walk(directory):
        for file in files:
            file_path = os.path.join(root, file)
            try:
                file_size = os.path.getsize(file_path)
                total_files += 1
                total_size += file_size
                
                ext = Path(file).suffix.lower()
                if ext in file_types:
                    file_types[ext] += 1
                else:
                    file_types[ext] = 1
            except (OSError, IOError):
                continue
    
    return {
        "exists": True,
        "total_files": total_files,
        "total_size": total_size,
        "total_size_formatted": format_file_size(total_size),
        "file_types": file_types
    }


def print_project_status(base_dir: str):
    """
    Print status of all project directories.
    
    Args:
        base_dir: Base project directory
    """
    dirs = [
        "data/videos",
        "data/frames", 
        "data/frames_unique",
        "data/embeddings",
        "data/indexes",
        "data/clusters"
    ]
    
    print("Project Directory Status:")
    print("=" * 50)
    
    for dir_path in dirs:
        full_path = os.path.join(base_dir, dir_path)
        stats = get_directory_stats(full_path)
        
        if stats["exists"]:
            print(f"{dir_path:20} | {stats['total_files']:6} files | {stats['total_size_formatted']:>8}")
        else:
            print(f"{dir_path:20} | Not found")


if __name__ == "__main__":
    # Example usage
    base_dir = "."
    print_project_status(base_dir)
