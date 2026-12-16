from _kit import sc, q, summary, facts, GA
TOPIC = 'Basics of Computers and Computer Applications'; PART = 1; SUBJ = GA
TITLE = 'Basics of Computers'
LEAD = 'Parts of a computer, memory and storage units, input and output devices, software, shortcuts and internet basics.'
SCENES = [
 facts('Parts of a computer', 'A computer takes input, processes it and gives output.', [
    ('The CPU, or central processing unit, is the brain of the computer.', 'CPU = brain'),
    ('Keyboard, mouse and scanner are input devices.', 'Input: keyboard, mouse, scanner'),
    ('Monitor, printer and speakers are output devices.', 'Output: monitor, printer, speakers')]),
 sc('Memory units',
    ('A bit is a 0 or a 1. 8 bits make 1 byte.', '8 bits = 1 byte'),
    ('1,024 bytes make 1 kilobyte, 1,024 kilobytes make 1 megabyte, and 1,024 megabytes make 1 gigabyte.', '1 KB = 1,024 B · 1 MB = 1,024 KB · 1 GB = 1,024 MB'),
    ('RAM is temporary working memory that is lost when power goes off. ROM keeps its contents.', 'RAM: volatile · ROM: non-volatile')),
 q('How many bits make one byte?', ['4', '8', '16', '1,024'], 1, '8 bits make 1 byte.'),
 facts('Software', 'Software tells the hardware what to do.', [
    ('An operating system, like Windows, Linux or Android, runs the computer.', 'OS: Windows, Linux, Android'),
    ('Application software does a task, like a word processor or a spreadsheet.', 'Applications: word processor, spreadsheet'),
    ('A virus is harmful software; antivirus software protects against it.', 'Virus vs antivirus')]),
 facts('Common shortcuts', 'Keyboard shortcuts save time.', [
    ('Control C copies, Control X cuts, and Control V pastes.', 'Ctrl + C copy · Ctrl + X cut · Ctrl + V paste'),
    ('Control Z undoes the last action, and Control S saves.', 'Ctrl + Z undo · Ctrl + S save')]),
 facts('Internet basics', 'The internet connects computers worldwide.', [
    ('The World Wide Web was invented by Tim Berners-Lee.', 'WWW: Tim Berners-Lee'),
    ('URL stands for Uniform Resource Locator, the address of a web page. HTTP stands for HyperText Transfer Protocol.', 'URL · HTTP'),
    ('Email lets you send messages; phishing emails try to steal your passwords.', 'Phishing: steals passwords')]),
 q('Which shortcut is used to undo the last action?', ['Ctrl + Y', 'Ctrl + Z', 'Ctrl + U', 'Ctrl + X'], 1, 'Ctrl + Z undoes the last action.'),
 q('Which of these is an output device?', ['Scanner', 'Printer', 'Keyboard', 'Mouse'], 1, 'A printer gives output; the others are input devices.'),
 summary(('CPU is the brain; know input and output devices.', 'CPU · input · output'),
         ('8 bits make a byte; each next unit is 1,024 times bigger.', '8 bits · 1,024'),
         ('RAM is volatile, ROM is not. Learn the common shortcuts.', 'RAM/ROM · shortcuts')),
]
assert 2**10 == 1024
