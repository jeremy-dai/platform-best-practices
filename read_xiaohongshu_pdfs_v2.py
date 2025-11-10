#!/usr/bin/env python3
"""
Script to read and extract content from Xiaohongshu strategy PDFs using PyMuPDF
"""

import os
import sys

try:
    import fitz  # PyMuPDF
except ImportError:
    print("PyMuPDF not installed. Installing...")
    os.system("pip install pymupdf")
    import fitz


def read_pdf_with_pymupdf(pdf_path):
    """
    Read and extract text from a PDF file using PyMuPDF

    Args:
        pdf_path: Path to the PDF file

    Returns:
        Extracted text content
    """
    try:
        doc = fitz.open(pdf_path)
        num_pages = len(doc)

        print(f"\n{'='*80}")
        print(f"Reading: {os.path.basename(pdf_path)}")
        print(f"Total pages: {num_pages}")
        print(f"{'='*80}\n")

        text_content = []
        for page_num in range(num_pages):
            page = doc[page_num]
            text = page.get_text()
            if text.strip():  # Only add non-empty pages
                text_content.append(f"\n{'='*80}\n--- Page {page_num + 1} ---\n{'='*80}\n{text}")
            else:
                text_content.append(f"\n{'='*80}\n--- Page {page_num + 1} (No text extracted) ---\n{'='*80}\n")

        doc.close()
        return "\n".join(text_content)
    except Exception as e:
        print(f"Error reading {pdf_path}: {str(e)}")
        return None


def main():
    """Main function to read all Xiaohongshu PDFs"""

    # Define PDF files to read
    pdf_files = [
        "data/如何做好内容爆文进阶指南.pdf",
        "data/小红书、抖音、视频号等+6+大平台违禁词盘点.pdf",
        "data/小红书引导互动爆款点击文案结构.pdf"
    ]

    all_content = {}

    for pdf_file in pdf_files:
        if os.path.exists(pdf_file):
            content = read_pdf_with_pymupdf(pdf_file)
            if content:
                all_content[pdf_file] = content

                # Save extracted content to text file
                output_file = pdf_file.replace('.pdf', '_pymupdf.txt')
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✓ Extracted content saved to: {output_file}\n")
        else:
            print(f"✗ File not found: {pdf_file}\n")

    return all_content


if __name__ == "__main__":
    print("Xiaohongshu PDF Reader (PyMuPDF Version)")
    print("=" * 80)

    content = main()

    print("\n" + "=" * 80)
    print(f"Successfully processed {len(content)} PDF files")
    print("=" * 80)
