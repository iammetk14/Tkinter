from tkinter import *
window=Tk()
window.title=('My Profile Card')
window.geometry=('400*380')
title=Label(window, text='My Profile Card', fg='purple',bg='lightblue',width=35)
title.grid()
name_label=Label(window,text='name:', fg='black',bg='yellow',width=25)
name_label.grid()
name_entry=Entry(window, fg='blue',bg='red',width=20)
name_entry.grid()
hobby_label=Label(window,text='Type your hobby here',fg='yellow',bg='green')
hobby_label.grid()
hobby_entry=Entry(window, fg='blue',bg='white', width=30)
hobby_entry.grid()
#add frame with About me box inside.
about_frame=Frame(window, relief=RAISED, borderwidth=2)
about_frame.grid()
about_label=Label(about_frame,text='About me:')
about_label.pack()
about_text=Text(about_frame,fg='green', bg='yellow',width=40,height=5)
about_text.pack()
submit_button=Button(window,text='Show my card:',fg='white',bg='black',width=20)
submit_button.grid()

window.mainloop()


