# Computer Knowledge

SSC CHSL Tier 2 has a Computer Knowledge module of 15 questions. It is qualifying, but a candidate who fails it is not selected, so it deserves a careful read. The questions come from four areas: computer organisation, software and Microsoft Office, the internet and email, and networking and cyber security. The basics are in the Computer Basics section of the General Knowledge chapter; this chapter goes deeper.

## Computer Organisation

**Block structure.** Every computer has input units, a central processing unit (CPU), memory, and output units, connected by buses that carry data (data bus), addresses (address bus) and control signals (control bus). The **motherboard** is the main circuit board that holds the CPU, memory slots and connectors. The **SMPS** (switched-mode power supply) converts mains power for the components.

**The CPU.** The ALU performs arithmetic and logical operations; the control unit fetches each instruction from memory, decodes it and directs its execution (the fetch–decode–execute cycle); registers hold the data and instructions in use (the program counter holds the address of the next instruction; the accumulator holds results). Processor speed is measured in hertz (gigahertz today); a multi-core processor has several processing units on one chip. A **GPU** (graphics processing unit) handles images and video.

**Memory hierarchy.** From fastest and smallest to slowest and largest: registers, cache, main memory (RAM), and secondary storage (SSD, hard disk, optical disc, tape).

- **RAM** is volatile. Dynamic RAM (DRAM) must be refreshed and is used for main memory; static RAM (SRAM) is faster and is used for cache.
- **ROM** is non-volatile. Types: PROM (programmable once), EPROM (erasable with ultraviolet light) and EEPROM (erasable electrically; flash memory is a form of EEPROM). ROM holds the **BIOS** (basic input/output system), the firmware that starts the computer and runs the POST (power-on self-test) before loading the operating system ("booting").
- **Virtual memory** uses part of the hard disk as if it were RAM when RAM is full.
- **Secondary storage.** Hard disks store data magnetically on platters divided into tracks and sectors; solid-state drives use flash memory, have no moving parts and are faster. Optical discs: CD (about 700 MB), DVD (4.7 GB single layer) and Blu-ray (25 GB per layer), read by laser.

**Ports and connectors.** USB (universal serial bus) for most devices; HDMI for high-definition video and audio; VGA for older monitors; Ethernet (RJ-45) for wired networks; audio jacks. Bluetooth and Wi-Fi connect wirelessly.

**Types of computer.** By size and power: supercomputers (fastest; used for weather forecasting and scientific work; India's PARAM series was developed by C-DAC, and PARAM 8000 was India's first, in 1991), mainframes (large organisations, many users), minicomputers, and microcomputers (personal computers, laptops, tablets, smartphones). By data handled: analog (continuous data), digital (discrete data) and hybrid.

**Data representation.** Computers store everything in binary. A character is stored using a code: ASCII uses 7 or 8 bits per character; **Unicode** covers the scripts of all languages, including Indian scripts. To convert decimal to binary, divide by 2 repeatedly and read the remainders from bottom to top: 13 → 1101. To convert binary to decimal, add the place values of the 1s: 1101 = 8 + 4 + 0 + 1 = 13. Each octal digit corresponds to 3 binary digits and each hexadecimal digit to 4.

## Software and Operating Systems

**Kinds of software.** System software (operating systems, device drivers, utilities); application software (word processors, spreadsheets, browsers, games); and programming software (compilers, interpreters, editors). **Freeware** is free to use; **shareware** is free to try for a limited period; **open-source** software makes its source code available to modify (Linux, LibreOffice, Firefox); **proprietary** software is owned and licensed (Windows, MS Office).

**Functions of an operating system.** It manages processes (programs in execution), memory, files and devices; provides a user interface; and controls security and access. **Multitasking** runs several programs apparently at once; **multiprocessing** uses several processors; **time-sharing** divides processor time among users; a **real-time OS** responds within strict time limits (used in aircraft and industrial control). A GUI (graphical user interface) uses windows, icons, menus and a pointer; a CLI (command-line interface), such as MS-DOS, uses typed commands.

**Microsoft Windows.** The desktop is the main screen; the taskbar at the bottom shows running programs and the Start button; the **Recycle Bin** holds deleted files until it is emptied (Shift + Delete deletes permanently, bypassing it); **File Explorer** manages files and folders; the **Control Panel** and Settings change system options; the **Task Manager** (Ctrl + Shift + Esc) shows running programs and can end one that is not responding. A file's extension shows its type: .docx (Word), .xlsx (Excel), .pptx (PowerPoint), .pdf, .txt (plain text), .jpg and .png (images), .mp3 (audio), .mp4 (video), .exe (program), .zip (compressed archive), .html (web page).

**Programming languages.** Machine language (binary; first generation), assembly language (mnemonics; second generation), high-level languages (C, C++, Java, Python; third generation), and fourth-generation languages such as SQL for databases. A **compiler** translates a whole program before it runs; an **interpreter** translates and runs one line at a time; an **assembler** translates assembly language. An error in a program is a **bug**, and removing it is **debugging**.

## MS Word in Detail

**Interface.** The **Ribbon** holds tabs (File, Home, Insert, Design, Layout, References, Mailings, Review, View), each with groups of commands. The Quick Access Toolbar sits above it, and the status bar below shows the page number and word count.

**What each tab does.**

- **Home:** clipboard (cut, copy, paste, Format Painter, which copies formatting), font (bold, italic, underline, size, colour), paragraph (alignment, bullets, numbering, line spacing, indents) and styles.
- **Insert:** pages (cover page, blank page, page break), tables, pictures, shapes, SmartArt, charts, hyperlinks, header, footer, page numbers, text box, WordArt, symbols and equations.
- **Layout:** margins, orientation (portrait or landscape), page size, columns, breaks, indentation and spacing.
- **References:** table of contents, footnotes and endnotes, citations and bibliography, captions, index.
- **Mailings:** **Mail Merge**, which combines a main document (a letter) with a data source (a list of names and addresses) to create personalised copies; envelopes and labels.
- **Review:** spelling and grammar (F7), thesaurus (Shift + F7), word count, comments, **Track Changes** (records edits so that they can be accepted or rejected) and protection.
- **View:** Print Layout (the default), Read Mode, Web Layout, Outline and Draft views; zoom; rulers and gridlines.

**Word shortcuts.** Ctrl + B bold, Ctrl + I italic, Ctrl + U underline, Ctrl + E centre, Ctrl + L left align, Ctrl + R right align, Ctrl + J justify, Ctrl + N new document, Ctrl + O open, Ctrl + W close, Ctrl + H find and replace, Ctrl + K insert hyperlink, Ctrl + Enter page break, Ctrl + ] and Ctrl + [ increase and decrease font size, Ctrl + Home and Ctrl + End go to the start and end of the document, F12 Save As.

## MS Excel in Detail

**Structure.** A **workbook** (file) holds **worksheets** (sheets), each a grid of rows (numbered 1, 2, 3 …; over a million in modern versions) and columns (lettered A, B, C … up to XFD, 16,384 columns). A **cell** is identified by its column and row (C5); a **range** by its corners (A1:C5). The active cell is the selected one; its address shows in the Name Box, and its content in the Formula Bar.

**Formulas and functions.** Every formula begins with "=". Operators follow BODMAS-like precedence: brackets, then ^ (power), then * and /, then + and −. Common functions:

| Function | Result |
|---|---|
| =SUM(A1:A10) | Total of the range |
| =AVERAGE(B1:B5) | Arithmetic mean |
| =MAX(), =MIN() | Largest and smallest value |
| =COUNT() | Number of cells containing numbers |
| =COUNTA() | Number of non-empty cells |
| =IF(A1>=40,"Pass","Fail") | One value if a condition is true, another if false |
| =ROUND(A1,2) | Rounds to 2 decimal places |
| =VLOOKUP(value, table, column, FALSE) | Looks up a value in the first column of a table and returns a value from another column |
| =CONCAT() or & | Joins text |
| =TODAY(), =NOW() | Current date; current date and time |

**Cell references.** A **relative** reference (A1) changes when a formula is copied to another cell; an **absolute** reference ($A$1) does not; a **mixed** reference ($A1 or A$1) fixes only the column or the row. Pressing F4 cycles through these forms.

**Common errors.** #DIV/0! (division by zero), #VALUE! (wrong type of data), #REF! (invalid cell reference), #NAME? (unrecognised function name), #N/A (value not available, often from a failed lookup), and ##### (column too narrow to display the number).

**Other features.** Sort and Filter arrange and select rows; **conditional formatting** colours cells according to their values; **charts** (column, bar, line, pie, scatter) present data visually; a **pivot table** summarises large data sets; **freeze panes** keeps headings visible while scrolling; AutoFill extends a series by dragging the fill handle. F2 edits the active cell; Ctrl + ; inserts today's date; Alt + = inserts AutoSum; Shift + F11 inserts a new sheet.

## MS PowerPoint and Other Office Programs

**PowerPoint.** A presentation is made of **slides**. Views: Normal (for editing), Slide Sorter (thumbnails for rearranging), Notes Page, Reading View and Slide Show. The **Slide Master** controls the design of all slides at once; **themes** and **layouts** give a consistent look. **Transitions** are effects between slides; **animations** are effects on objects within a slide. F5 starts the show from the first slide, Shift + F5 from the current slide, and Esc ends it. Ctrl + M inserts a new slide. Speaker notes are visible to the presenter but not the audience.

**Other programs.** MS Access is a database program: data are stored in **tables** of records (rows) and fields (columns); a **primary key** uniquely identifies each record; queries retrieve data, forms enter it and reports present it. MS Outlook manages email, calendar and contacts. Comparable free programs include LibreOffice Writer, Calc and Impress, and Google Docs, Sheets and Slides, which work in a browser and save to the cloud.

## Internet and Email

**How the internet works.** Data travel in **packets** using the TCP/IP protocols (TCP breaks data into packets and reassembles them; IP addresses and routes them). Every connected device has an **IP address**: IPv4 addresses have 32 bits (written as four numbers, such as 192.168.1.1), and IPv6 addresses have 128 bits. **DNS** translates domain names into IP addresses. An **ISP** (internet service provider) connects users to the internet.

**The web.** A **website** is a collection of web pages on a web server; a **browser** displays them; **HTML** describes their structure, CSS their style and JavaScript their behaviour. A **URL** has parts: the protocol (https://), the domain name (www.example.gov.in) and the path. Domain endings show the type or country: .com (commercial), .org (organisation), .edu (education), .gov (government), .net (network), .in (India). **Cookies** are small files websites store in the browser to remember users; the **cache** stores copies of pages to load them faster. A **search engine** (Google, Bing) indexes the web; a **bookmark** saves a page's address.

**Protocols.** HTTP and HTTPS (web pages; the S means encrypted with SSL/TLS), FTP (file transfer), SMTP (sending email), POP3 and IMAP (receiving email; IMAP keeps mail synchronised on the server), and Telnet (remote login).

**Email.** An address has the form username@domain. **To** is for main recipients, **CC** (carbon copy) sends a visible copy, and **BCC** (blind carbon copy) sends a copy without showing the address to others. Attachments are files sent with a message. **Spam** is unwanted bulk email. Reply answers only the sender; Reply All answers everyone; Forward sends the message to someone new. Drafts hold unsent messages, and the Outbox holds messages waiting to be sent.

**Other services.** Cloud storage (Google Drive, OneDrive), video conferencing, e-commerce, internet banking and UPI, and social media. The **Internet of Things** (IoT) connects everyday devices to the internet. India's **DigiLocker** stores official documents digitally.

## Networking and Cyber Security

**Network types.** PAN (personal area network, such as Bluetooth devices around one person), LAN (a building), MAN (a city), WAN (a country or the world). An **intranet** is a private network within an organisation; an **extranet** gives outsiders limited access to it.

**Topologies.** Bus (all devices on one cable; a break stops the network), star (all devices connected to a central hub or switch; the most common), ring (each device connected to two others in a loop), mesh (every device connected to every other; very reliable) and tree (a hierarchy of stars).

**Devices.** A **hub** sends data to all connected devices; a **switch** sends it only to the intended device; a **router** connects different networks and chooses paths; a **modem** converts digital signals to analog and back (modulation and demodulation); a **gateway** connects networks using different protocols; a **repeater** boosts signals over long distances; a **NIC** (network interface card) connects a computer to a network and has a unique MAC address.

**Transmission media.** Wired: twisted-pair cable, coaxial cable and optical fibre (which carries light, is the fastest and is immune to electrical interference). Wireless: radio waves (Wi-Fi), microwaves and infrared. Data transfer speed is measured in bits per second (bps, Mbps, Gbps). The **bandwidth** of a connection is its capacity.

**Threats.** Malware is any harmful software: virus, worm, trojan, ransomware, spyware, adware (unwanted advertisements), keylogger (records keystrokes), rootkit (hides inside the system) and botnet (a network of infected computers controlled by an attacker). **Phishing** tricks users into revealing passwords through fake emails or websites; **vishing** does the same by voice calls and **smishing** by SMS. **Hacking** is unauthorised access to a system. A **denial-of-service attack** floods a server so that legitimate users cannot reach it. **Identity theft** uses stolen personal details. **Spoofing** disguises a message or website as coming from a trusted source.

**Protection.** Strong passwords (long, mixing letters, numbers and symbols, never reused), two-factor authentication, antivirus software kept updated, firewalls (which filter traffic between a network and the internet), encryption (which scrambles data so that only someone with the key can read it), regular backups, and software updates that fix security holes. A secure website shows "https" and a padlock. Never share OTPs, PINs or passwords, and check a sender's address before clicking links.

**Cyber law in India.** The **Information Technology Act, 2000** gives legal recognition to electronic records and digital signatures and defines cyber offences. **CERT-In** (Indian Computer Emergency Response Team) responds to cyber security incidents. Cyber crimes can be reported on the national cyber crime portal (cybercrime.gov.in) or on the helpline number 1930.

## Common Keyboard Shortcuts

| Shortcut | Action |
|---|---|
| Ctrl + C / X / V | Copy / cut / paste |
| Ctrl + Z / Y | Undo / redo |
| Ctrl + A | Select all |
| Ctrl + S / P | Save / print |
| Ctrl + F / H | Find / find and replace |
| Ctrl + N / O / W | New / open / close |
| Ctrl + Tab | Switch tabs in a browser |
| Alt + Tab | Switch between open programs |
| Alt + F4 | Close the active window |
| Windows key + D | Show the desktop |
| Windows key + E | Open File Explorer |
| Windows key + L | Lock the computer |
| Ctrl + Alt + Delete | Security options (Task Manager, lock, sign out) |
| Ctrl + Shift + Esc | Task Manager |
| F1 | Help |
| F2 | Rename a file (Windows); edit a cell (Excel) |
| F5 | Refresh (browser); slide show (PowerPoint) |
| F7 | Spelling and grammar (Word) |
| F11 | Full screen (browser) |
| F12 | Save As (Office) |
| Print Screen | Capture the screen |
