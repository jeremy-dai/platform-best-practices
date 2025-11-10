#!/usr/bin/env python3
"""
Script to extract images from PDFs for visual analysis
"""

import os
import sys

try:
    import fitz  # PyMuPDF
except ImportError:
    print("PyMuPDF not installed. Installing...")
    os.system("pip install pymupdf")
    import fitz


def extract_images_from_pdf(pdf_path, output_dir):
    """
    Extract all images from a PDF file

    Args:
        pdf_path: Path to the PDF file
        output_dir: Directory to save extracted images
    """
    try:
        doc = fitz.open(pdf_path)
        num_pages = len(doc)

        pdf_name = os.path.splitext(os.path.basename(pdf_path))[0]
        pdf_output_dir = os.path.join(output_dir, pdf_name)
        os.makedirs(pdf_output_dir, exist_ok=True)

        print(f"\n{'='*80}")
        print(f"Extracting images from: {os.path.basename(pdf_path)}")
        print(f"Total pages: {num_pages}")
        print(f"Output directory: {pdf_output_dir}")
        print(f"{'='*80}\n")

        image_count = 0
        for page_num in range(num_pages):
            page = doc[page_num]

            # Get images on the page
            image_list = page.get_images()

            if image_list:
                print(f"Page {page_num + 1}: Found {len(image_list)} image(s)")

                for img_index, img in enumerate(image_list):
                    xref = img[0]
                    base_image = doc.extract_image(xref)
                    image_bytes = base_image["image"]
                    image_ext = base_image["ext"]

                    # Save image
                    image_filename = f"page_{page_num + 1:03d}_img_{img_index + 1:02d}.{image_ext}"
                    image_path = os.path.join(pdf_output_dir, image_filename)

                    with open(image_path, "wb") as img_file:
                        img_file.write(image_bytes)

                    image_count += 1
                    print(f"  ✓ Saved: {image_filename}")
            else:
                # If no images found, try to render the page as an image
                print(f"Page {page_num + 1}: No embedded images, rendering page as image...")

                # Render page to image (at 2x resolution for better quality)
                mat = fitz.Matrix(2, 2)
                pix = page.get_pixmap(matrix=mat)

                image_filename = f"page_{page_num + 1:03d}_rendered.png"
                image_path = os.path.join(pdf_output_dir, image_filename)

                pix.save(image_path)
                image_count += 1
                print(f"  ✓ Rendered and saved: {image_filename}")

        doc.close()
        print(f"\nTotal images extracted: {image_count}")
        return image_count

    except Exception as e:
        print(f"Error extracting images from {pdf_path}: {str(e)}")
        return 0


def main():
    """Main function to extract images from all Xiaohongshu PDFs"""

    # Define PDF files
    pdf_files = [
        "data/如何做好内容爆文进阶指南.pdf",
        "data/小红书、抖音、视频号等+6+大平台违禁词盘点.pdf",
        "data/小红书引导互动爆款点击文案结构.pdf"
    ]

    output_dir = "data/pdf_images"
    os.makedirs(output_dir, exist_ok=True)

    total_images = 0
    for pdf_file in pdf_files:
        if os.path.exists(pdf_file):
            count = extract_images_from_pdf(pdf_file, output_dir)
            total_images += count
        else:
            print(f"✗ File not found: {pdf_file}\n")

    print("\n" + "=" * 80)
    print(f"Extraction complete! Total images: {total_images}")
    print(f"Images saved to: {output_dir}")
    print("=" * 80)


if __name__ == "__main__":
    print("PDF Image Extractor")
    print("=" * 80)
    main()
