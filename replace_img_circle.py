import fitz
import sys

def main():
    pdf_path = "CV_Salem_Kamoun_AR.pdf"
    img_path = "me_circle.png"
    
    doc = fitz.open(pdf_path)
    
    img_list = []
    for page_num in range(len(doc)):
        page = doc.load_page(page_num)
        images = page.get_images(full=True)
        for img in images:
            xref = img[0]
            rects = page.get_image_rects(xref)
            img_list.append((page_num, xref, rects))
            
    print(f"Found {len(img_list)} images.")
    
    if len(img_list) > 0:
        for page_num, xref, rects in img_list:
            page = doc.load_page(page_num)
            for rect in rects:
                print(f"Replacing image at {rect} on page {page_num}")
                # We cover the old image with white to be safe, but since it's a circle it might leave corners?
                # Wait, the original image is a circle in the PDF? If the original image in the PDF is square and masked by something, covering it with a white square will ruin the background if there is a gradient.
                # BUT the original image is a square photo of the user! 
                # Let's just insert the new image on top of it.
                # If we don't draw a white square, the corners of the original image might show if it's larger.
                # But our new image `me_circle.png` has a white border which should cover it nicely.
                page.insert_image(rect, filename=img_path)
                
    doc.save("CV_Salem_Kamoun_AR_updated.pdf")
    print("Saved as CV_Salem_Kamoun_AR_updated.pdf")

if __name__ == "__main__":
    main()
