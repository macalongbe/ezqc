#!/usr/bin/env python3
"""
Extract all images from a PDF using PyMuPDF (fitz).
Outputs images to a specified directory, organized by page.
"""

import sys
import os
from pathlib import Path

try:
    import fitz  # PyMuPDF
except ImportError:
    print("PyMuPDF not installed. Installing...")
    import subprocess
    subprocess.run([sys.executable, "-m", "pip", "install", "pymupdf"], check=True)
    import fitz


def extract_images(pdf_path: str, output_dir: str):
    """Extract all images from a PDF file."""
    pdf_path = Path(pdf_path).resolve()
    output_dir = Path(output_dir).resolve()
    
    if not pdf_path.exists():
        print(f"Error: PDF not found at {pdf_path}")
        sys.exit(1)
    
    # Create output directory
    images_dir = output_dir / "extracted_images"
    images_dir.mkdir(parents=True, exist_ok=True)
    
    doc = fitz.open(str(pdf_path))
    
    total_images = 0
    total_pages_with_images = 0
    
    print(f"Opening: {pdf_path.name}")
    print(f"Total pages: {len(doc)}")
    print(f"Output directory: {images_dir}")
    print("-" * 50)
    
    for page_num in range(len(doc)):
        page = doc[page_num]
        image_list = page.get_images()
        
        if image_list:
            total_pages_with_images += 1
            page_dir = images_dir / f"page_{page_num + 1:04d}"
            page_dir.mkdir(exist_ok=True)
            
            for img_index, img in enumerate(image_list):
                xref = img[0]
                base_image = doc.extract_image(xref)
                
                image_bytes = base_image["image"]
                image_ext = base_image["ext"]
                
                # Try to get image dimensions
                try:
                    width = base_image.get("width", 0)
                    height = base_image.get("height", 0)
                    colorspace = base_image.get("colorspace", "unknown")
                except:
                    width, height, colorspace = 0, 0, "unknown"
                
                # Generate filename
                filename = f"img_{page_num + 1:04d}_{img_index + 1:04d}.{image_ext}"
                filepath = page_dir / filename
                
                # Save image
                with open(filepath, "wb") as f:
                    f.write(image_bytes)
                
                total_images += 1
                
                print(f"  Page {page_num + 1:04d}: {filename} "
                      f"({width}x{height}, {colorspace}, {len(image_bytes):,} bytes)")
    
    total_pages = len(doc)
    doc.close()
    
    print("-" * 50)
    print(f"Extraction complete!")
    print(f"  Total pages: {total_pages}")
    print(f"  Pages with images: {total_pages_with_images}")
    print(f"  Total images extracted: {total_images}")
    print(f"  Output: {images_dir}")


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python extract_images.py <pdf_path> [output_dir]")
        print("  pdf_path: Path to the PDF file")
        print("  output_dir: Output directory (default: ./extracted)")
        sys.exit(1)
    
    pdf_path = sys.argv[1]
    output_dir = sys.argv[2] if len(sys.argv) > 2 else "./extracted"
    
    extract_images(pdf_path, output_dir)
