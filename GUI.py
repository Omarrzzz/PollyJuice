import customtkinter as ctk
from tkinter import filedialog, messagebox
from PIL import Image
import numpy as np
from prototype import *
from filters import *
from simple_image_handler import *



ctk.set_appearance_mode("dark")
ctk.set_default_color_theme("blue")



class App(ctk.CTk):
    def __init__(self):
        # setup
        super().__init__()
        self.minsize(896,504)
        w,h = 896, 504
        self.update_idletasks()
        scale = self._get_window_scaling()
        x = (self.winfo_screenwidth() - w) // 2
        y = (self.winfo_screenheight() - h) // 2
        self.geometry(f"{w}x{h}+{x}+{y}")
        self.title("PollyJuice")

        # stores a copy of the original image 
        self.original = None
        # the currently working copy
        self.img = None
        # makes a transperent frame inside the main window
        self.screen = ctk.CTkFrame(self, fg_color="transparent")
        # stretches horizontally and vertically and take up any extra space if you resize the window
        self.screen.pack(fill="both", expand=True)

        self.show_home()

        # Run
        self.mainloop()
        





    # delete the previous 
    def clear(self):
        for w in self.screen.winfo_children():
            w.destroy()





    # Defines a helper that draws the preview inside whatever container
    def make_preview(self, parent, max_size=(540, 420)):
        pil = Image.fromarray(self.img)
        # Scales the image down in place so it fits inside 540×420 while preserving its original aspect ratio
        pil.thumbnail(max_size)
        # Wraps the Pillow image in CustomTkinter's image format so it can render it
        ctk_img = ctk.CTkImage(light_image=pil, dark_image=pil, size=pil.size)
        # Creates a label widget holding that image and Centers the image label
        lbl = ctk.CTkLabel(parent, image=ctk_img, text="")
        lbl.pack(expand=True, fill="both", padx=12, pady=12)
        
        return lbl






    # Home Screen
    def show_home(self):
        self.clear()
        box = ctk.CTkFrame(self.screen, fg_color="transparent")
        # using relative axises to place the box
        box.place(relx=0.5, rely=0.5, anchor="center")

        banner = r"""
 ____    ___   _      _     __   __        _   _   _   ___    ____  _____
|  _ \  / _ \ | |    | |    \ \ / /       | | | | | | |_ _|  / ___|| ____|
| |_) || | | || |    | |     \ V /     _  | | | | | |  | |  | |  |  _|
|  __/ | |_| || |___ | |___   | |     | |_| | | |_| |  | |  | |___ | |___
|_|     \___/ |_____||_____|  |_|      \___/   \___/  |___|  \____||_____|
"""
        ctk.CTkLabel(
            box,
            text=banner,
            font=("Consolas", 13, "bold"),
            text_color="#00D4FF",
            justify="left",
        ).pack(pady=(0, 6))

        ctk.CTkLabel(
            box,
            text="This app is for the HAlf-Blood prince",
            text_color="gray70",
        ).pack(pady=(0, 28))

        ctk.CTkButton(
            box,
            text="Import Image",
            width=200,
            height=44,
            command=self.import_image,
        ).pack()






    def import_image(self):
        # Opens the OS's native "Open File" window filtered to only show .png, .jpg, .jpeg .bmp
        path = filedialog.askopenfilename(filetypes=[("Images", "*.png *.jpg *.jpeg *.bmp")])
        if not path:
            return
        # opens the image file with Pillow
        self.original = np.array(Image.open(path).convert("RGB"), dtype=np.uint8)
        # Creates a separate working copy of that matrix in self.img
        self.img = self.original.copy()        
        # Remembers the active filter across redraws
        self.selected_filter = "Brightness"  
        # Clears the Home screen
        self.show_editor()






    # The second screen that contains the filters and image preview
    def show_editor(self):
        self.clear()
        side = ctk.CTkFrame(self.screen, width=240, corner_radius=12)
        side.pack(side="left", fill="y", padx=12, pady=12)
        side.pack_propagate(False)

        ctk.CTkLabel(side, text="Filters", font = ("Arial", 20, "bold")).pack(pady=(20, 12))

        # Track the currently selected filter from the dropdown menu
        self.choice = ctk.StringVar(value=self.selected_filter)
        # Initialize the intensity slider using the default filter's min/max bounds
        self.slider = ctk.CTkSlider(side, from_=0, to=2)
        # Display the numeric value of the slider
        self.val_lbl = ctk.CTkLabel(side, text="1.00", text_color="#00D4FF")





        def on_slider_move(v):
            cfg = FILTER_CONFIG[self.choice.get()]
            if cfg is not None:
                is_int = cfg[3]
                self.val_lbl.configure(text=f"{int(round(v))}" if is_int else f"{v:.2f}")

        self.slider.configure(command=on_slider_move)





        def update_slider(name):
            # Saves the new choice whenever the user changes the dropdown
            self.selected_filter = name  
            
            cfg = FILTER_CONFIG[name]
            if cfg is None:
                # Hides both the value label and slider when they're not needed
                self.val_lbl.pack_forget()
                self.slider.pack_forget()
            else:
                lo, hi, default, is_int, steps = cfg
                self.slider.configure(state="normal", from_=lo, to=hi, number_of_steps=steps)
                self.slider.set(default)
                self.val_lbl.configure(text=f"{int(default)}" if is_int else f"{default:.2f}")

                # Show the value label and slider back
                self.val_lbl.pack(pady=(10, 2), before=apply_btn)
                self.slider.pack(fill="x", padx=16, pady=(0, 14), before=apply_btn)





        # Dropdown menu
        ctk.CTkOptionMenu(
            side,
            values=list(FILTER_CONFIG.keys()),
            variable=self.choice,
            command=update_slider,
        ).pack(fill="x", padx=16, pady=6)

        self.val_lbl.pack(pady=(10, 2))
        self.slider.configure(command=on_slider_move)
        self.slider.pack(fill="x", padx=16, pady=(0, 14))





        def apply():
            name = self.choice.get()
            cfg = FILTER_CONFIG[name]
            # Grab the function directly from filters.py by lowercasing the name
            func = getattr(filters, name.lower())

            if cfg is None:
                # Parameterless filter (Grayscale)
                h, w = self.img.shape[:2]
                self.img = func(self.img, h, w)
            else:
                # Parameterized filter round to int if is_int (cfg[3]) is True
                val = int(round(self.slider.get())) if cfg[3] else self.slider.get()
                self.img = func(self.img, val)

            self.show_editor()





        # Apply button
        apply_btn = ctk.CTkButton(side, text="Apply Filter", command = apply)
        apply_btn.pack(fill="x", padx=16, pady=6)





        # Sync slider visibility and range for the active filter
        update_slider(self.selected_filter)

        ctk.CTkButton(
            side,
            text="Reset Image",
            fg_color="#3a3d42",
            command=lambda: (setattr(self, "img", self.original.copy()), self.show_editor()),
        ).pack(fill="x", padx=16, pady=6)

        ctk.CTkButton(
            side,
            text="Finish & Export →",
            fg_color="#2d7d46",
            command=self.show_export,
        ).pack(side="bottom", fill="x", padx=16, pady=18)

        card = ctk.CTkFrame(self.screen, corner_radius=12)
        card.pack(side="right", expand=True, fill="both", padx=(0, 12), pady=12)
        self.make_preview(card)





    # final image preview and export/save options
    def show_export(self):
        self.clear()

        # Left container holding the final image preview
        card = ctk.CTkFrame(self.screen, corner_radius=12)
        card.pack(side="left", expand=True, fill="both", padx=12, pady=12)
        self.make_preview(card, max_size=(520, 420))

        # Right sidebar for export controls
        side = ctk.CTkFrame(self.screen, width=260, corner_radius=12)
        side.pack(side="right", fill="y", padx=(0, 12), pady=12)
        side.pack_propagate(False)

        # Sidebar heading and text entry field for the output file path
        ctk.CTkLabel(side, text="Export", font=("Arial", 20, "bold")).pack(pady=(20, 14))
        path_box = ctk.CTkEntry(side, placeholder_text="Output path...")
        path_box.pack(fill="x", padx=16, pady=6)





        def browse():
            path = filedialog.asksaveasfilename(
                defaultextension=".png",
                filetypes=[("PNG", "*.png"), ("JPEG", "*.jpg")],
            )
            # If the user chose a path, replace the entry box text with it
            if path:
                path_box.delete(0, "end")
                path_box.insert(0, path)





        def save():
            # Read and trim whitespace from the output path
            path = path_box.get().strip()
            # Warn the user and stop if no path was entered
            if not path:
                return messagebox.showwarning("Missing Path", "Pick a save path first.")
            # Convert the NumPy matrix back into a Pillow image and write it to disk
            Image.fromarray(self.img).save(path)
            messagebox.showinfo("Saved", f"Saved to:\n{path}")




        # Primary export actions
        ctk.CTkButton(side, text="Browse...", fg_color="#3a3d42", command=browse).pack(fill="x", padx=16, pady=4)
        ctk.CTkButton(side, text="Save Image", fg_color="#2d7d46", command=save).pack(fill="x", padx=16, pady=12)
        
        # Navigation buttons anchored to the bottom of the sidebar
        ctk.CTkButton(side, text="New Image", fg_color="transparent", border_width=1, command=self.show_home).pack(side="bottom", fill="x", padx=16, pady=(4, 16))
        ctk.CTkButton(side, text="← Keep Editing", command=self.show_editor).pack(side="bottom", fill="x", padx=16, pady=4)



# run the GUI app
App()