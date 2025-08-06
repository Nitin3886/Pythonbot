import tkinter as tk
from tkinter import ttk, scrolledtext
import time
import threading
from datetime import datetime

class ModernNursingBot:
    def __init__(self, root):
        self.root = root
        self.root.title("AIIMS Nursing College - Admission Assistant")
        self.root.geometry("1000x800")
        self.root.configure(bg='#f1f5f9')
        self.root.resizable(True, True)
        
        # Color scheme
        self.colors = {
            'primary': '#2563eb',
            'secondary': '#0891b2',
            'accent': '#059669',
            'bg_main': '#f1f5f9',
            'bg_chat': '#ffffff',
            'bg_input': '#f8fafc',
            'text_dark': '#1e293b',
            'text_light': '#64748b',
            'border': '#cbd5e1',
            'success': '#10b981',
            'warning': '#f59e0b'
        }
        
        self.setup_conversation()
        self.create_ui()
        self.start_conversation()

    def setup_conversation(self):
        self.step = 0
        self.user_data = {}
        self.conversation_active = True

    def create_ui(self):
        # Main container
        main_container = tk.Frame(self.root, bg=self.colors['bg_main'])
        main_container.pack(fill=tk.BOTH, expand=True, padx=15, pady=15)
        
        # Header
        self.create_header(main_container)
        
        # Chat container
        self.create_chat_container(main_container)
        
        # Input container (fixed at bottom)
        self.create_input_container(main_container)
        
        # Footer
        self.create_footer(main_container)

    def create_header(self, parent):
        # Header frame
        header = tk.Frame(parent, bg=self.colors['primary'], height=80)
        header.pack(fill=tk.X, pady=(0, 15))
        header.pack_propagate(False)
        
        # Content frame
        content = tk.Frame(header, bg=self.colors['primary'])
        content.pack(fill=tk.BOTH, expand=True, padx=20, pady=15)
        
        # Left side - Title
        left_frame = tk.Frame(content, bg=self.colors['primary'])
        left_frame.pack(side=tk.LEFT, fill=tk.Y)
        
        tk.Label(left_frame, text="🏥 AIIMS Nursing College", 
                font=("Arial", 16, "bold"), bg=self.colors['primary'], fg='white').pack(anchor='w')
        tk.Label(left_frame, text="Admission Assistant - Always Ready to Help", 
                font=("Arial", 10), bg=self.colors['primary'], fg='#93c5fd').pack(anchor='w')
        
        # Right side - Status
        right_frame = tk.Frame(content, bg=self.colors['primary'])
        right_frame.pack(side=tk.RIGHT, fill=tk.Y)
        
        status_frame = tk.Frame(right_frame, bg=self.colors['primary'])
        status_frame.pack(anchor='e', pady=10)
        
        tk.Label(status_frame, text="●", font=("Arial", 12), 
                bg=self.colors['primary'], fg=self.colors['success']).pack(side=tk.LEFT)
        tk.Label(status_frame, text="Online", font=("Arial", 10), 
                bg=self.colors['primary'], fg='white').pack(side=tk.LEFT, padx=(5, 0))

    def create_chat_container(self, parent):
        # Chat wrapper
        chat_wrapper = tk.Frame(parent, bg=self.colors['bg_chat'], relief=tk.SOLID, bd=1)
        chat_wrapper.pack(fill=tk.BOTH, expand=True, pady=(0, 15))
        
        # Chat area
        self.chat_area = scrolledtext.ScrolledText(
            chat_wrapper,
            wrap=tk.WORD,
            font=("Segoe UI", 11),
            bg=self.colors['bg_chat'],
            fg=self.colors['text_dark'],
            relief=tk.FLAT,
            bd=0,
            padx=20,
            pady=20,
            height=25
        )
        self.chat_area.pack(fill=tk.BOTH, expand=True)
        self.chat_area.config(state='disabled')
        
        # Configure message tags
        self.chat_area.tag_configure("bot", foreground=self.colors['text_dark'], 
                                    font=("Segoe UI", 11))
        self.chat_area.tag_configure("user", foreground=self.colors['primary'], 
                                    font=("Segoe UI", 11, "bold"))
        self.chat_area.tag_configure("timestamp", foreground=self.colors['text_light'], 
                                    font=("Segoe UI", 8))
        self.chat_area.tag_configure("highlight", background="#dbeafe", 
                                    foreground=self.colors['primary'])

    def create_input_container(self, parent):
        # Input container
        input_container = tk.Frame(parent, bg=self.colors['bg_main'], height=120)
        input_container.pack(fill=tk.X, pady=(0, 10))
        input_container.pack_propagate(False)
        
        # Quick replies frame
        self.quick_replies_frame = tk.Frame(input_container, bg=self.colors['bg_main'])
        self.quick_replies_frame.pack(fill=tk.X, pady=(0, 10))
        
        # Input box frame
        input_box_frame = tk.Frame(input_container, bg=self.colors['bg_input'], 
                                  relief=tk.SOLID, bd=1, height=50)
        input_box_frame.pack(fill=tk.X, padx=5)
        input_box_frame.pack_propagate(False)
        
        # Inner frame for padding
        inner_frame = tk.Frame(input_box_frame, bg=self.colors['bg_input'])
        inner_frame.pack(fill=tk.BOTH, expand=True, padx=10, pady=10)
        
        # Entry field
        self.entry = tk.Entry(
            inner_frame,
            font=("Segoe UI", 12),
            bg=self.colors['bg_input'],
            fg=self.colors['text_dark'],
            relief=tk.FLAT,
            bd=0,
            insertbackground=self.colors['primary']
        )
        self.entry.pack(side=tk.LEFT, fill=tk.X, expand=True, padx=(0, 10))
        self.entry.bind("<Return>", self.handle_input)
        
        # Send button
        self.send_btn = tk.Button(
            inner_frame,
            text="📤 Send",
            font=("Segoe UI", 10, "bold"),
            bg=self.colors['primary'],
            fg='white',
            relief=tk.FLAT,
            bd=0,
            padx=20,
            pady=5,
            cursor='hand2',
            command=self.handle_input
        )
        self.send_btn.pack(side=tk.RIGHT)
        
        # Status/typing indicator
        self.status_label = tk.Label(
            input_container,
            text="Type your message and press Enter or click Send",
            font=("Segoe UI", 9),
            bg=self.colors['bg_main'],
            fg=self.colors['text_light']
        )
        self.status_label.pack(pady=(5, 0))

    def create_footer(self, parent):
        footer = tk.Frame(parent, bg=self.colors['bg_main'], height=30)
        footer.pack(fill=tk.X)
        footer.pack_propagate(False)
        
        footer_text = "🔒 Secure Chat • 📞 +91-11-2659-3242 • 📧 admissions@aiimsnursing.edu.in"
        tk.Label(footer, text=footer_text, font=("Segoe UI", 8), 
                bg=self.colors['bg_main'], fg=self.colors['text_light']).pack(pady=8)

    def insert_message(self, sender, message):
        self.chat_area.config(state='normal')
        
        timestamp = datetime.now().strftime("%I:%M %p")
        
        if sender == "Bot":
            self.chat_area.insert(tk.END, f"🤖 Assistant • {timestamp}\n", "timestamp")
            self.chat_area.insert(tk.END, f"{message}\n\n", "bot")
        else:
            self.chat_area.insert(tk.END, f"👤 You • {timestamp}\n", "timestamp")
            self.chat_area.insert(tk.END, f"{message}\n\n", "user")
        
        self.chat_area.yview(tk.END)
        self.chat_area.config(state='disabled')

    def create_quick_replies(self, options):
        # Clear existing buttons
        for widget in self.quick_replies_frame.winfo_children():
            widget.destroy()
        
        if not options:
            return
        
        # Quick replies label
        tk.Label(self.quick_replies_frame, text="💬 Quick Replies:", 
                font=("Segoe UI", 9, "bold"), bg=self.colors['bg_main'], 
                fg=self.colors['text_dark']).pack(anchor='w', pady=(0, 5))
        
        # Buttons frame
        buttons_frame = tk.Frame(self.quick_replies_frame, bg=self.colors['bg_main'])
        buttons_frame.pack(fill=tk.X)
        
        for i, option in enumerate(options):
            btn = tk.Button(
                buttons_frame,
                text=option,
                font=("Segoe UI", 9),
                bg='white',
                fg=self.colors['text_dark'],
                relief=tk.SOLID,
                bd=1,
                padx=12,
                pady=6,
                cursor='hand2',
                command=lambda opt=option: self.quick_reply_clicked(opt)
            )
            btn.pack(side=tk.LEFT, padx=(0, 8), pady=2)
            
            # Hover effects
            btn.bind("<Enter>", lambda e, b=btn: b.config(bg=self.colors['primary'], fg='white'))
            btn.bind("<Leave>", lambda e, b=btn: b.config(bg='white', fg=self.colors['text_dark']))

    def quick_reply_clicked(self, option):
        self.entry.delete(0, tk.END)
        self.entry.insert(0, option)
        self.handle_input()

    def handle_input(self, event=None):
        if not self.conversation_active:
            return
        
        user_input = self.entry.get().strip()
        if not user_input:
            return
        
        # Show user message
        self.insert_message("You", user_input)
        self.entry.delete(0, tk.END)
        
        # Clear quick replies
        self.create_quick_replies([])
        
        # Show typing indicator
        self.status_label.config(text="🤖 Assistant is typing...", fg=self.colors['primary'])
        
        # Process response after delay
        self.root.after(1200, lambda: self.process_response(user_input.lower()))

    def is_positive(self, text):
        positive = ["yes", "y", "haan", "ha", "sure", "ok", "okay", "batao", 
                   "tell", "chahiye", "want", "interested", "proceed", "continue", "start"]
        return any(word in text.lower() for word in positive)

    def is_negative(self, text):
        negative = ["no", "n", "nahi", "nhi", "skip", "later", "not interested", 
                   "maybe later", "cancel", "exit"]
        return any(word in text.lower() for word in negative)

    def update_status(self, text, color=None):
        if color is None:
            color = self.colors['text_light']
        self.status_label.config(text=text, fg=color)

    def end_conversation(self, message):
        self.insert_message("Bot", message)
        self.conversation_active = False
        self.entry.config(state='disabled', bg='#e2e8f0')
        self.send_btn.config(state='disabled', bg='#94a3b8')
        self.update_status("Conversation ended. Thank you!", self.colors['success'])
        self.create_quick_replies([])

    def start_conversation(self):
        welcome_msg = """🎉 Welcome to AIIMS Nursing College!

I'm here to help you with:
✅ Admission requirements
✅ Course information
✅ Fees & scholarships
✅ Facilities & placement

🎯 Ready to start your nursing career journey?"""
        
        self.root.after(800, lambda: self.insert_message("Bot", welcome_msg))
        self.root.after(1000, lambda: self.create_quick_replies([
            "Yes, I'm interested!", 
            "Tell me about the course", 
            "Not right now"
        ]))
        self.root.after(1200, lambda: self.update_status("Choose a quick reply or type your response"))

    def process_response(self, user_input):
        # Reset status
        self.update_status("Type your message and press Enter or click Send")
        
        if self.step == 0:  # Initial interest
            if self.is_negative(user_input):
                msg = """No worries at all! 😊

Feel free to return anytime you're ready. We're always here to help!

📞 Contact: +91-11-2659-3242
📧 Email: admissions@aiimsnursing.edu.in

Have a great day! 🌟"""
                self.end_conversation(msg)
            else:
                msg = """Excellent! Let's check your eligibility first. 📋

📚 B.Sc Nursing Requirements:
✅ 12th grade completed
✅ Biology as main subject
✅ Minimum 50% marks
✅ Age: 17-35 years

👨‍🎓 Did you study Biology in your 12th grade?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, I studied Biology",
                    "No, I didn't study Biology",
                    "I'm not sure"
                ])
                self.step = 1

        elif self.step == 1:  # Biology check
            if self.is_positive(user_input) or "biology" in user_input or "studied" in user_input:
                msg = """🎉 Perfect! You're eligible for admission!

🏥 B.Sc Nursing Program (4 Years):
• Comprehensive nursing education
• Clinical training in top hospitals
• Professional certification
• Excellent career prospects

📊 Program Stats:
• Duration: 4 years
• Seats Available: 60
• Next Batch: August 2025
• Placement Rate: 95%

What would you like to know more about?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Tell me about fees",
                    "Show facilities",
                    "Admission process"
                ])
                self.step = 2
            else:
                msg = """I understand your concern. 📚

Unfortunately, Biology is mandatory for B.Sc Nursing admission. However, you have options:

💡 Alternatives:
• Complete Biology through NIOS (Open School)
• Consider other healthcare programs
• Explore diploma courses first

📞 Our counselors can guide you: +91-11-2659-3242

Would you like information about alternative programs?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, show alternatives",
                    "I'll complete Biology first",
                    "Thank you"
                ])
                self.step = 6  # Skip to end

        elif self.step == 2:  # Main information
            if "fees" in user_input or "cost" in user_input or "money" in user_input:
                msg = """💰 Complete Fee Structure:

📊 Annual Fees:
• Tuition Fee: ₹75,000
• Lab & Equipment: ₹15,000
• Library Access: ₹5,000
• Registration: ₹5,000
• Total: ₹1,00,000 per year

🏠 Hostel (Optional):
• Room Rent: ₹40,000/year
• Mess Charges: ₹35,000/year

💳 Payment Options:
• Semester-wise payments
• Education loan assistance
• Multiple scholarship options

Want to know about scholarships?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, show scholarships",
                    "Tell me about facilities",
                    "How to apply?"
                ])
                self.step = 3
            
            elif "facilities" in user_input or "hostel" in user_input or "campus" in user_input:
                msg = """🏥 World-Class Facilities:

🏠 Hostel Features:
• AC rooms with Wi-Fi
• 24/7 security & CCTV
• Nutritious mess meals
• Recreation & sports facilities
• Dedicated study areas

📚 Academic Infrastructure:
• Modern simulation labs
• Digital library with e-books
• Smart classrooms
• High-tech equipment
• Research facilities

🚌 Additional Amenities:
• College bus service
• Medical facility on campus
• Counseling services
• Career guidance center

Ready to see our fee structure?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, show fees",
                    "Tell me about placements",
                    "How to apply?"
                ])
                self.step = 3
            
            else:  # Admission process
                msg = """📋 Admission Process:

📅 Important Timeline:
• Applications Open: March 1, 2025
• Last Date: May 15, 2025
• Entrance Exam: June 2025
• Results: July 2025
• Classes Begin: August 2025

📝 Required Documents:
• 10th & 12th mark sheets
• Transfer certificate
• Character certificate
• Medical fitness certificate
• ID proof & photos

🎯 Selection Process:
• Written entrance exam
• Personal interview
• Document verification
• Medical checkup

Want to know about the entrance exam?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, tell me about exam",
                    "What about fees?",
                    "Show me facilities"
                ])
                self.step = 4

        elif self.step == 3:  # Detailed information
            if "scholarship" in user_input:
                msg = """🎓 Scholarship Opportunities:

💰 Available Scholarships:
• Merit Scholarship: Up to ₹50,000/year
• Need-based Aid: Up to ₹30,000/year
• Government Schemes: ₹20,000-₹40,000
• Minority Scholarships: As per eligibility

📋 Eligibility Criteria:
• Academic Excellence (75%+ marks)
• Family income criteria
• Category-based reservations
• Sports/cultural achievements

🏆 Special Benefits:
• Topper gets full fee waiver
• Research project funding
• International exchange programs

Ready to start your admission process?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, let's start!",
                    "Tell me about placements",
                    "I need more time"
                ])
                self.step = 4
            
            elif "placement" in user_input or "job" in user_input or "career" in user_input:
                msg = """📈 Outstanding Placement Record:

🎯 Placement Statistics:
• Placement Rate: 95%
• Average Package: ₹3.5-6 LPA
• Highest Package: ₹8 LPA
• Top Recruiters: AIIMS, Max, Fortis, Apollo

🌟 Career Opportunities:
• Staff Nurse in top hospitals
• Government health services
• International placements (UAE, UK)
• Higher studies (M.Sc Nursing)
• Administrative & teaching roles

🏥 Training Partners:
• AIIMS Delhi
• Safdarjung Hospital
• Max Healthcare
• Fortis Hospital Chain

Ready to begin your journey?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, I want to apply!",
                    "Tell me about scholarships",
                    "How to apply?"
                ])
                self.step = 4
            
            else:
                msg = """Let me help you with the admission process! 🚀

📋 Next Steps:
1. Check eligibility ✅ (You qualify!)
2. Prepare required documents
3. Fill online application
4. Appear for entrance exam
5. Complete admission formalities

🎯 Entrance Exam Details:
• Subjects: Biology, Chemistry, Physics, English, GK
• Duration: 3 hours
• Total Questions: 180
• Exam Mode: Online/Offline

📞 Need assistance?
• Call: +91-11-2659-3242
• Email: admissions@aiimsnursing.edu.in

Ready to get started?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, help me apply!",
                    "Send me application link",
                    "I'll call you"
                ])
                self.step = 5

        elif self.step == 4:  # Pre-final step
            if "apply" in user_input or "start" in user_input or "yes" in user_input:
                msg = """🎉 Excellent! Let's get you started!

📝 Application Process:
1. Visit: www.aiimsnursing.edu.in/apply
2. Create account with email/phone
3. Fill application form
4. Upload documents
5. Pay application fee: ₹1,000
6. Submit & print application

🎫 Special Offer:
Use referral code: CHAT2025
(For priority processing)

📞 Immediate Help:
• WhatsApp: +91-98765-43210
• Call: +91-11-2659-3242

Shall I arrange a callback for you?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "Yes, arrange callback",
                    "I'll apply online",
                    "Send me the link"
                ])
                self.step = 5
            else:
                msg = """No problem! Take your time. 😊

📋 What We've Covered:
✅ Eligibility confirmed
✅ Course details shared
✅ Fees & scholarships explained
✅ Facilities & placement info
✅ Admission process outlined

📞 When You're Ready:
• Call: +91-11-2659-3242
• Email: admissions@aiimsnursing.edu.in
• Visit: www.aiimsnursing.edu.in

🎯 Remember:
• Applications open March 1, 2025
• 60 seats available
• You meet all requirements!

Is there anything else you'd like to know?"""
                self.insert_message("Bot", msg)
                self.create_quick_replies([
                    "I'm ready to apply now!",
                    "Schedule campus visit",
                    "That's all, thank you!"
                ])
                self.step = 5

        elif self.step == 5:  # Final step
            if "callback" in user_input or "call" in user_input:
                msg = """📞 Callback Arranged Successfully!

✅ What happens next:
• Our admission counselor will call you within 2 hours
• They'll guide you through the entire process
• Help with document preparation
• Assist with online application

📋 Information Shared:
• Your interest in B.Sc Nursing
• Eligibility confirmed
• Preferred contact time: As per your availability

🎯 Meanwhile, you can:
• Visit: www.aiimsnursing.edu.in
• Prepare your documents
• Share with family/friends

Thank you for choosing AIIMS Nursing College! 🌟"""
                self.end_conversation(msg)
            
            elif "online" in user_input or "link" in user_input:
                msg = """🌐 Online Application Links:

📝 Direct Application:
🔗 www.aiimsnursing.edu.in/apply

📋 Information Portal:
🔗 www.aiimsnursing.edu.in/admissions

📞 Support:
• Helpline: +91-11-2659-3242
• WhatsApp: +91-98765-43210
• Email: admissions@aiimsnursing.edu.in

🎫 Don't forget:
• Use referral code: CHAT2025
• Keep documents ready
• Application fee: ₹1,000

Best of luck with your application! 🎉"""
                self.end_conversation(msg)
            
            else:
                msg = """🙏 Thank you for your interest in AIIMS Nursing College!

📋 Summary:
✅ Eligibility confirmed
✅ Complete information provided
✅ Ready for admission process
✅ All queries addressed

📞 Stay Connected:
• Applications open: March 1, 2025
• Call anytime: +91-11-2659-3242
• Email: admissions@aiimsnursing.edu.in
• Website: www.aiimsnursing.edu.in

🎯 We look forward to welcoming you to our nursing family!

Have a wonderful day! 🌟"""
                self.end_conversation(msg)

        elif self.step == 6:  # Alternative path
            msg = """Thank you for your interest! 🙏

📚 Alternative Options:
• Complete Biology through NIOS
• Diploma in Nursing (1 year)
• Healthcare Management courses
• Medical Laboratory Technology

📞 Our counselors can guide you:
• Call: +91-11-2659-3242
• Email: info@aiimsnursing.edu.in

🎯 Come back once you complete Biology - we'll be here to help!

Best wishes for your educational journey! 🌟"""
            self.end_conversation(msg)

if __name__ == "__main__":
    root = tk.Tk()
    app = ModernNursingBot(root)
    root.mainloop()
