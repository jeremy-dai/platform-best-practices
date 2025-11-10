#!/usr/bin/env python3
"""
Script to read and extract content from Xiaohongshu strategy PDFs
"""

import os
import sys

try:
    import PyPDF2
except ImportError:
    print("PyPDF2 not installed. Installing...")
    os.system("pip install PyPDF2")
    import PyPDF2


def read_pdf(pdf_path):
    """
    Read and extract text from a PDF file

    Args:
        pdf_path: Path to the PDF file

    Returns:
        Extracted text content
    """
    try:
        with open(pdf_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)
            num_pages = len(pdf_reader.pages)

            print(f"\n{'='*80}")
            print(f"Reading: {os.path.basename(pdf_path)}")
            print(f"Total pages: {num_pages}")
            print(f"{'='*80}\n")

            text_content = []
            for page_num in range(num_pages):
                page = pdf_reader.pages[page_num]
                text = page.extract_text()
                text_content.append(f"\n--- Page {page_num + 1} ---\n{text}")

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
            content = read_pdf(pdf_file)
            if content:
                all_content[pdf_file] = content

                # Save extracted content to text file
                output_file = pdf_file.replace('.pdf', '_extracted.txt')
                with open(output_file, 'w', encoding='utf-8') as f:
                    f.write(content)
                print(f"✓ Extracted content saved to: {output_file}\n")
        else:
            print(f"✗ File not found: {pdf_file}\n")

    return all_content


if __name__ == "__main__":
    print("Xiaohongshu PDF Reader")
    print("=" * 80)

    content = main()

    print("\n" + "=" * 80)
    print(f"Successfully processed {len(content)} PDF files")
    print("=" * 80)
