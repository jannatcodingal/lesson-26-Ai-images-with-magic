import requests
from PIL import Image, ImageEnhance, ImageFilter
from io import BytesIO
from config import HF_API_KEY
def generate_image_from_text(prompt):
    API_URL='https://router.huggingface.co/models/stabilityai/stable-diffusion-3-medium-diffusers'
    headers={"Authorization":f"Bearer {HF_API_KEY}"}
    payload={"inputs":prompt}
    response=requests.post(API_URL,headers=headers,json=payload)
    if response.status_code==200:
        image=Image.open(BytesIO(response.content))
        return image
    else:
        raise Exception(f'Request failed with status code {response.status_code}: {response.text}')
def daylight_effect(image):
    enhancer=ImageEnhance.Brightness(image)
    bright_image=enhancer.enhance(0.3)
    enhancer=ImageEnhance.Contrast(bright_image)
    contrast_image=enhancer.enhance(0.1)
    soft_focus_image=contrast_image.filter(ImageFilter.GaussianBlur(radius=1))
    return soft_focus_image
def night_modd_effect(image):
    enhancer=ImageEnhance.Brightness(image)
    dark_image=enhancer.enhance(0.2)
    enhancer=ImageEnhance.Contrast(dark_image)
    contrast_image=enhancer.enhance(0.4)
    sharp_image=contrast_image.filter(ImageFilter.UnsharpMask(radius=0.5, percent=150, threshold=3))
    return sharp_image
def main():
    print("Welcome to the post_processing Magic Workshop!")
    print("This prgram generates an image from text and applies post-processing effects")
    print("Type 'exit' to quit.\n")
    while True:
        user_input=input("Enter a text prompt for image generation (or 'exit' to quit): ")
        if user_input.lower()=='exit':
            print("Goodbye!")
            break
        try:
            print("Generating image...")
            generated_image=generate_image_from_text(user_input)
            print("Applying post-processing effects...")
            final_image=daylight_effect(generated_image)
            final_image=night_modd_effect(final_image)
            final_image.show()
            save_option=input("Do you want to save the image? (yes/no): ")
            if save_option.lower()=='yes':
                file_name=input("Enter the filename (without extensions): ").strip()
                final_image.save(f"{file_name}.png")
                print(f"Image saved as {file_name}.png")
                print("-"* 80 + "\n")
        except Exception as e:
            print(f"An error occurred: {e}")
if __name__=="__main__":
    main()