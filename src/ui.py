"""
User Interface Module
Modern Tkinter GUI for the secure password generator application.
"""

import tkinter as tk
from tkinter import ttk, messagebox
import threading
from typing import Dict, Any

from password_generator import PasswordGenerator, PasswordConfig
from clipboard_manager import ClipboardManager


class PasswordGeneratorUI:
    """
    Modern GUI for the password generator application.
    
    Provides an intuitive interface for generating secure passwords with
    customizable options and real-time strength analysis.
    """
    
    # Color scheme
    COLORS = {
        'primary': '#2196F3',
        'primary_dark': '#1976D2',
        'success': '#4CAF50',
        'warning': '#FF9800',
        'danger': '#F44336',
        'background': '#F5F5F5',
        'surface': '#FFFFFF',
        'text': '#212121',
        'text_secondary': '#757575'
    }
    
    # Strength colors
    STRENGTH_COLORS = {
        'Very Weak': '#F44336',
        'Weak': '#FF5722',
        'Medium': '#FF9800',
        'Strong': '#8BC34A',
        'Very Strong': '#4CAF50'
    }
    
    def __init__(self):
        """Initialize the application UI."""
        self.generator = PasswordGenerator()
        self.clipboard_manager = ClipboardManager()
        
        # Initialize main window
        self.root = tk.Tk()
        self._setup_window()
        self._setup_style()
        self._create_widgets()
        self._setup_bindings()
        
        # Generate initial password
        self._generate_password()
    
    def _setup_window(self):
        """Configure the main application window."""
        self.root.title("🔐 Secure Password Generator")
        self.root.geometry("600x700")
        self.root.minsize(500, 600)
        self.root.configure(bg=self.COLORS['background'])
        
        # Center window on screen
        self.root.update_idletasks()
        width = self.root.winfo_width()
        height = self.root.winfo_height()
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        
        # Set icon (if available)
        try:
            # You can add an icon file here
            # self.root.iconbitmap('icon.ico')
            pass
        except:
            pass
    
    def _setup_style(self):
        """Configure ttk styles for modern appearance."""
        style = ttk.Style()
        style.theme_use('clam')
        
        # Configure styles
        style.configure('Title.TLabel', 
                       font=('Segoe UI', 18, 'bold'),
                       background=self.COLORS['background'],
                       foreground=self.COLORS['text'])
        
        style.configure('Heading.TLabel',
                       font=('Segoe UI', 11, 'bold'),
                       background=self.COLORS['background'],
                       foreground=self.COLORS['text'])
        
        style.configure('Password.TEntry',
                       font=('Consolas', 12),
                       fieldbackground=self.COLORS['surface'])
        
        style.configure('Copy.TButton',
                       font=('Segoe UI', 12, 'bold'),
                       foreground='white',
                       relief='raised',
                       borderwidth=2)
        
        style.map('Copy.TButton',
                 background=[('active', '#1976D2'),   # Darker blue on hover
                           ('!active', '#2196F3')],   # Bright blue normally
                 relief=[('pressed', 'sunken'),
                        ('!pressed', 'raised')])
        
        style.configure('Generate.TButton',
                       font=('Segoe UI', 10, 'bold'))
        
        style.map('Generate.TButton',
                 background=[('active', self.COLORS['primary_dark']),
                           ('!active', self.COLORS['primary'])])
    
    def _create_widgets(self):
        """Create and layout all UI widgets."""
        # Main container
        main_frame = ttk.Frame(self.root)
        main_frame.pack(fill='both', expand=True, padx=20, pady=20)
        
        # Title with keyboard shortcuts
        title_frame = ttk.Frame(main_frame)
        title_frame.pack(pady=(0, 20))
        
        title_label = ttk.Label(title_frame, 
                               text="🔐 Secure Password Generator",
                               style='Title.TLabel')
        title_label.pack()
        
        shortcuts_label = ttk.Label(title_frame,
                                   text="F5: Generate • Ctrl+C: Copy • Esc: Clear",
                                   font=('Segoe UI', 9),
                                   foreground=self.COLORS['text_secondary'])
        shortcuts_label.pack(pady=(5, 0))
        
        # Password length section
        self._create_length_section(main_frame)
        
        # Character options section
        self._create_options_section(main_frame)
        
        # Generate button
        self._create_generate_button(main_frame)
        
        # Password display section
        self._create_password_section(main_frame)
        
        # Strength meter section
        self._create_strength_section(main_frame)
        
        # Clear button section (separate from copy button)
        self._create_clear_section(main_frame)
    
    def _create_length_section(self, parent):
        """Create password length configuration section."""
        length_frame = ttk.LabelFrame(parent, text="Password Length", padding=15)
        length_frame.pack(fill='x', pady=(0, 20))
        
        # Length slider
        self.length_var = tk.IntVar(value=12)
        length_slider = ttk.Scale(length_frame,
                                 from_=4, to=128,
                                 variable=self.length_var,
                                 orient='horizontal',
                                 command=self._on_length_change)
        length_slider.pack(fill='x', pady=(0, 10))
        
        # Length display
        self.length_display = ttk.Label(length_frame,
                                       text="Length: 12 characters",
                                       style='Heading.TLabel')
        self.length_display.pack()
    
    def _create_options_section(self, parent):
        """Create character type selection section."""
        options_frame = ttk.LabelFrame(parent, text="Character Types", padding=15)
        options_frame.pack(fill='x', pady=(0, 20))
        
        # Checkbox variables
        self.uppercase_var = tk.BooleanVar(value=True)
        self.lowercase_var = tk.BooleanVar(value=True)
        self.numbers_var = tk.BooleanVar(value=True)
        self.symbols_var = tk.BooleanVar(value=True)
        self.exclude_ambiguous_var = tk.BooleanVar(value=False)
        
        # Create checkboxes
        checkboxes = [
            ("✓ Uppercase Letters (A-Z)", self.uppercase_var),
            ("✓ Lowercase Letters (a-z)", self.lowercase_var),
            ("✓ Numbers (0-9)", self.numbers_var),
            ("✓ Symbols (!@#$%^&*)", self.symbols_var),
            ("⚠ Exclude Ambiguous (0,O,1,l,I)", self.exclude_ambiguous_var)
        ]
        
        for text, var in checkboxes:
            checkbox = ttk.Checkbutton(options_frame,
                                     text=text,
                                     variable=var,
                                     command=self._on_option_change)
            checkbox.pack(anchor='w', pady=2)
    
    def _create_generate_button(self, parent):
        """Create the main generate button."""
        self.generate_button = ttk.Button(parent,
                                         text="🎲 Generate Secure Password",
                                         style='Generate.TButton',
                                         command=self._generate_password)
        self.generate_button.pack(pady=20)
    
    def _create_password_section(self, parent):
        """Create password display section."""
        password_frame = ttk.LabelFrame(parent, text="Generated Password", padding=15)
        password_frame.pack(fill='x', pady=(0, 20))
        
        # Password entry
        self.password_var = tk.StringVar()
        self.password_entry = ttk.Entry(password_frame,
                                       textvariable=self.password_var,
                                       style='Password.TEntry',
                                       state='readonly',
                                       font=('Consolas', 12))
        self.password_entry.pack(fill='x', pady=(0, 15))
        
        # COPY BUTTON - RIGHT HERE WHERE YOU CAN SEE IT!
        copy_button_frame = tk.Frame(password_frame, bg='white')
        copy_button_frame.pack(fill='x', pady=(0, 10))
        
        # HUGE, BRIGHT COPY BUTTON
        self.copy_button = tk.Button(copy_button_frame,
                                   text="📋 COPY PASSWORD TO CLIPBOARD",
                                   font=('Arial', 14, 'bold'),
                                   bg='#FF4444',  # Bright red so you can't miss it!
                                   fg='white',
                                   command=self._copy_password,
                                   padx=30,
                                   pady=15,
                                   relief='raised',
                                   borderwidth=3)
        self.copy_button.pack(pady=10)
        
        # Success message right below copy button
        self.copy_status_label = tk.Label(copy_button_frame, 
                                        text="",
                                        font=('Arial', 12, 'bold'),
                                        bg='white')
        self.copy_status_label.pack()
        
        # Make password selectable even when readonly
        self.password_entry.bind('<Button-1>', self._select_password)
    
    def _create_strength_section(self, parent):
        """Create password strength analysis section."""
        strength_frame = ttk.LabelFrame(parent, text="Password Strength", padding=15)
        strength_frame.pack(fill='x', pady=(0, 20))
        
        # Strength meter
        self.strength_meter = ttk.Progressbar(strength_frame,
                                            mode='determinate',
                                            length=300)
        self.strength_meter.pack(fill='x', pady=(0, 10))
        
        # Strength label
        self.strength_label = ttk.Label(strength_frame,
                                       text="Strength: Very Strong",
                                       style='Heading.TLabel')
        self.strength_label.pack(pady=(0, 10))
        
        # Feedback text
        self.feedback_text = tk.Text(strength_frame,
                                   height=3,
                                   wrap='word',
                                   font=('Segoe UI', 9),
                                   state='disabled')
        self.feedback_text.pack(fill='x')
    
    def _create_clear_section(self, parent):
        """Create clear button section."""
        clear_frame = ttk.Frame(parent)
        clear_frame.pack(fill='x', pady=10)
        
        # Clear button
        clear_button = tk.Button(clear_frame,
                               text="🗑 Clear Password",
                               font=('Arial', 10),
                               bg='#666666',
                               fg='white',
                               command=self._clear_password,
                               padx=15,
                               pady=5)
        clear_button.pack()
    
    def _setup_bindings(self):
        """Setup keyboard and event bindings."""
        # Keyboard shortcuts
        self.root.bind('<F5>', lambda e: self._generate_password())
        self.root.bind('<Control-c>', lambda e: self._copy_password())
        self.root.bind('<Control-n>', lambda e: self._generate_password())
        self.root.bind('<Escape>', lambda e: self._clear_password())
    
    def _on_length_change(self, value):
        """Handle password length slider changes."""
        length = int(float(value))
        self.length_display.config(text=f"Length: {length} characters")
        self._generate_password()
    
    def _on_option_change(self):
        """Handle character type option changes."""
        # Ensure at least one option is selected
        if not any([self.uppercase_var.get(), self.lowercase_var.get(),
                   self.numbers_var.get(), self.symbols_var.get()]):
            # Re-enable the last option that was turned off
            self.uppercase_var.set(True)
            messagebox.showwarning("Invalid Selection", 
                                 "At least one character type must be selected!")
            return
        
        self._generate_password()
    
    def _generate_password(self):
        """Generate a new password based on current configuration."""
        try:
            # Create configuration
            config = PasswordConfig(
                length=self.length_var.get(),
                uppercase=self.uppercase_var.get(),
                lowercase=self.lowercase_var.get(),
                numbers=self.numbers_var.get(),
                symbols=self.symbols_var.get(),
                exclude_ambiguous=self.exclude_ambiguous_var.get()
            )
            
            # Generate password
            password = self.generator.generate_password(config)
            self.password_var.set(password)
            
            # Update strength analysis
            self._update_strength_analysis(password)
            
            # Clear status  
            # (No status label needed here - we have copy_status_label)
            
        except ValueError as e:
            messagebox.showerror("Generation Error", str(e))
    
    def _update_strength_analysis(self, password: str):
        """Update the password strength analysis display."""
        analysis = self.generator.analyze_strength(password)
        
        # Update progress bar
        self.strength_meter.config(value=analysis['score'])
        
        # Update strength label with color
        strength_level = analysis['level']
        color = self.STRENGTH_COLORS.get(strength_level, self.COLORS['text'])
        self.strength_label.config(text=f"Strength: {strength_level}")
        
        # Update feedback text
        self.feedback_text.config(state='normal')
        self.feedback_text.delete('1.0', 'end')
        
        feedback_text = f"Score: {analysis['score']}/100\n"
        feedback_text += f"Entropy: ~{analysis['entropy']} bits\n"
        feedback_text += "\n".join(analysis['feedback'])
        
        self.feedback_text.insert('1.0', feedback_text)
        self.feedback_text.config(state='disabled')
    
    def _copy_password(self):
        """Copy the current password to clipboard."""
        password = self.password_var.get()
        if not password:
            messagebox.showwarning("No Password", "Please generate a password first!")
            return
        
        if not self.clipboard_manager.is_available():
            messagebox.showerror("Clipboard Error", 
                               "Clipboard functionality not available. "
                               "Please install pyperclip: pip install pyperclip")
            return
        
        # Copy with auto-clear after 30 seconds
        success = self.clipboard_manager.copy_password(password, auto_clear_seconds=30)
        
        if success:
            # Show success message right below the copy button
            self.copy_status_label.config(text="✅ PASSWORD COPIED SUCCESSFULLY! ✅", 
                                        fg='green')
            
            # Also show popup for extra confirmation
            messagebox.showinfo("SUCCESS!", 
                              "🎉 Password copied to clipboard!\n\n" +
                              "You can now paste it anywhere!\n\n" +
                              "🔒 Auto-clears in 30 seconds for security.")
            
            # Clear status message after 8 seconds
            self.root.after(8000, lambda: self.copy_status_label.config(text=""))
        else:
            messagebox.showerror("Copy Error", "Failed to copy password to clipboard!")
    
    def _clear_password(self):
        """Clear the current password and reset the form."""
        self.password_var.set("")
        self.strength_meter.config(value=0)
        self.strength_label.config(text="Strength: -")
        self.feedback_text.config(state='normal')
        self.feedback_text.delete('1.0', 'end')
        self.feedback_text.config(state='disabled')
        self.copy_status_label.config(text="")
        
        # Cancel any pending clipboard clear
        self.clipboard_manager.cancel_auto_clear()
    
    def _select_password(self, event):
        """Select all text in password entry when clicked."""
        self.password_entry.select_range(0, 'end')
        return 'break'
    
    def run(self):
        """Start the application main loop."""
        self.root.mainloop()
    
    def _create_tooltip(self, widget, text):
        """Create a tooltip for a widget."""
        def on_enter(event):
            tooltip = tk.Toplevel()
            tooltip.wm_overrideredirect(True)
            tooltip.wm_geometry(f"+{event.x_root+10}+{event.y_root+10}")
            
            label = tk.Label(tooltip, text=text, 
                           background="#ffffe0", 
                           relief="solid", 
                           borderwidth=1,
                           font=("Segoe UI", 9))
            label.pack()
            
            widget.tooltip = tooltip
        
        def on_leave(event):
            if hasattr(widget, 'tooltip'):
                widget.tooltip.destroy()
                del widget.tooltip
        
        widget.bind("<Enter>", on_enter)
        widget.bind("<Leave>", on_leave)