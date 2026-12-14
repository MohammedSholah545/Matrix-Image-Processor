import cv2
import numpy as np 
import tkinter as tk 
from tkinter import filedialog ,messagebox
from PIL import Image ,ImageTk 
class ImageprocessorApp :
      def __init__(self , root) :
           self.root = root 
           self .root .title ("Image Processor")
           self .root .geometry ("950x650")
           self .root .config(bg ="#1e1e1e")
           self .original_image = None
           self .processed_image = None 

           title_Label = tk.Label(root ,text="Image Processor" , font = ("Arial" , 18 , "bold ") , bg ="#1e1e1e" , fg = "White")
           title_Label .pack(pady=10)

           btn_frame = tk.Frame (root , bg ="#1e1e1e")
           btn_frame .pack(pady = 10)
           
           self .create_button (btn_frame , "Load Image " , self .load_image , "#2196F3")
           self .create_button (btn_frame , "Gray Scale " , self .convert_to_gray , "#4CAF50")
           self .create_button (btn_frame , "Black & White " , self .convert_to_black_white ,"#FF9800")
           self .create_button (btn_frame , "Flip " , self .flip_image , "#9C27B0")
           self .create_button (btn_frame , "Save Photo " , self .save_image , "#607D8B")

           self .canvas_frame = tk.Frame (root , bg ="#1e1e1e")
           self .canvas_frame .pack(pady=20)

           self .panal_original = tk.Label (self.canvas_frame , bg ="#2d2d2d" , text = "Original Image " , fg = "White" )
           self .panal_original.grid (row = 0 , column = 0 , padx = 15) 

           self .panal_processed = tk.Label (self .canvas_frame, bg = "#2d2d2d" , text = " Processer Image" , fg = "White"  )
           self .panal_processed.grid (row = 0 , column = 1 , padx = 15)

           tk.Scale(root , from_ = -100 , to = 100 , orient = tk.HORIZONTAL , label = "Brightness" , bg = "#1e1e1e" , fg = "White" , troughcolor ="#2d2d2d" , highlightthickness = 0 , length = 300 , command =self.slide_brightness).pack (pady=5)

      def create_button (self , parent , text , command , color ):
          btn = tk.Button (parent , text = text , command = command , font =("Arial ", 11 , "bold "), bg = color , fg = "White" , padx=10 ,pady = 5 , relief = "flat")
          btn.pack (side = tk.LEFT , padx = 5)

      def load_image (self) :
            file_path = filedialog.askopenfilename (filetypes =[("Image Files" , "*.jpg *.jpeg *.png *.bmp")])
            if file_path :
                self .original_image = cv2.imread (file_path)
                self .processed_image = self .original_image .copy()
                self .display_image (self .original_image , self .panal_original)
                self .display_image (self .processed_image , self .panal_processed)

      def display_image (self , image , panel) :
            
          img_rgb = cv2.cvtColor (image , cv2.COLOR_BGR2RGB)
          img_pil = Image.fromarray (img_rgb).resize((500 , 500))
          img_tk = ImageTk.PhotoImage (img_pil)
          panel .config (image = img_tk , text = "")
          panel .image = img_tk 

      def convert_to_gray (self) :
          if self .original_image is not None :

              gray = cv2.cvtColor (self .original_image , cv2.COLOR_BGR2GRAY)

              self.processed_image = cv2.cvtColor (gray , cv2.COLOR_GRAY2BGR)
              self .display_image (self .processed_image , self .panal_processed)
          else :
               messagebox.showerror ("Error" , "Please load an image first.")


      def convert_to_black_white (self) : 
          if self .original_image is not None :
                gray = cv2.cvtColor (self .original_image , cv2.COLOR_BGR2GRAY)
                _, bw = cv2.threshold (gray , 127 , 255 , cv2.THRESH_BINARY)
                self .processed_image = cv2.cvtColor (bw , cv2.COLOR_GRAY2BGR)
                self .display_image (self .processed_image , self .panal_processed)
          else :
                messagebox.showerror ("Error" , "Please load an image first.")

      def flip_image (self) :
          if self .original_image is not None :

              self .processed_image = cv2.flip (self .processed_image , 1)
              self .display_image (self .processed_image , self .panal_processed)
          else :
                messagebox.showerror ("Error" , "Please load an image first.") 

      def save_image (self) :
          if self .processed_image is not None :
                file_path = filedialog.asksaveasfilename (defaultextension = ".png", filetypes =[("PNG Files" , "*.png") , ("JPEG Files" , "*.jpg")])
          if file_path :
                cv2.imwrite (file_path , self .processed_image)
                messagebox.showinfo ("Success" , "Image saved successfully.")
          else: 
                messagebox.showerror ("Error" , "Please process an image first.")
      def slide_brightness (self , val ):
          if self .original_image is not None :
              self.processed_image = cv2.convertScaleAbs (self .original_image , alpha = 1 , beta = int (val))
              self .display_image (self .processed_image , self .panal_processed)

if __name__ == "__main__":
     root = tk.Tk()
     app = ImageprocessorApp (root)
     root.mainloop() 


