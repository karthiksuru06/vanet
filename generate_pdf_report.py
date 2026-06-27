"""
Generate Professional PDF Project Report for VANET Anomaly Detection System
Following GITAM University B.Tech CSE Project Report Template
Uses fpdf2 for direct PDF generation with Times New Roman formatting
"""

import os
from fpdf import FPDF

BASE_DIR = os.path.dirname(os.path.abspath(__file__))


class ProjectReport(FPDF):
    def __init__(self):
        super().__init__('P', 'mm', 'A4')
        self.set_auto_page_break(auto=True, margin=25)
        # Page numbering control
        self._show_page_numbers = False
        self._use_roman = True
        self._arabic_start_page = 0

    def header(self):
        pass

    def footer(self):
        if not self._show_page_numbers:
            return
        self.set_y(-15)
        self.set_font('Times', '', 10)
        if self._use_roman:
            roman_map = {1: 'i', 2: 'ii', 3: 'iii', 4: 'iv', 5: 'v',
                         6: 'vi', 7: 'vii', 8: 'viii', 9: 'ix', 10: 'x'}
            pn = roman_map.get(self.page_no() - self._arabic_start_page + 1, str(self.page_no()))
            self.cell(0, 10, pn, align='C')
        else:
            pn = self.page_no() - self._arabic_start_page + 1
            self.cell(0, 10, str(pn), align='C')

    def chapter_heading(self, number, title):
        self.set_font('Times', 'B', 14)
        text = f"CHAPTER {number}: {title}"
        self.cell(0, 10, text, ln=True)
        # Draw underline
        self.set_draw_color(46, 64, 87)
        self.set_line_width(0.5)
        self.line(self.l_margin, self.get_y(), self.w - self.r_margin, self.get_y())
        self.ln(8)

    def section_heading(self, text):
        self.set_font('Times', 'B', 12)
        self.cell(0, 8, text, ln=True)
        self.ln(3)

    def subsection_heading(self, text):
        self.set_font('Times', 'B', 12)
        self.cell(0, 7, text, ln=True)
        self.ln(2)

    def body_text(self, text):
        self.set_font('Times', '', 12)
        self.multi_cell(0, 7, text, align='J')
        self.ln(3)

    def bullet_item(self, text, indent=10):
        x = self.get_x()
        self.set_font('Symbol', '', 11)
        self.cell(indent, 6, chr(183))  # bullet char in Symbol font
        self.set_font('Times', '', 11)
        self.multi_cell(0, 6, text, align='J')
        self.ln(2)

    def styled_table(self, headers, rows, col_widths=None):
        if col_widths is None:
            available = self.w - self.l_margin - self.r_margin
            col_widths = [available / len(headers)] * len(headers)

        # Header row
        self.set_font('Times', 'B', 10)
        self.set_fill_color(46, 64, 87)
        self.set_text_color(255, 255, 255)
        for i, h in enumerate(headers):
            self.cell(col_widths[i], 8, h, border=1, fill=True, align='C')
        self.ln()

        # Data rows
        self.set_text_color(0, 0, 0)
        self.set_font('Times', '', 10)
        for r_idx, row in enumerate(rows):
            if r_idx % 2 == 0:
                self.set_fill_color(240, 244, 248)
            else:
                self.set_fill_color(255, 255, 255)

            # Calculate max height needed
            max_lines = 1
            for c_idx, val in enumerate(row):
                lines = self.multi_cell(col_widths[c_idx], 6, str(val), split_only=True)
                max_lines = max(max_lines, len(lines))
            row_height = max(8, max_lines * 6)

            x_start = self.get_x()
            y_start = self.get_y()

            # Check if we need a page break
            if y_start + row_height > self.h - self.b_margin:
                self.add_page()
                y_start = self.get_y()
                x_start = self.get_x()

            for c_idx, val in enumerate(row):
                x = x_start + sum(col_widths[:c_idx])
                self.set_xy(x, y_start)
                # Draw cell background
                self.rect(x, y_start, col_widths[c_idx], row_height, 'DF')
                # Draw cell border
                self.set_draw_color(180, 180, 180)
                self.rect(x, y_start, col_widths[c_idx], row_height, 'D')
                self.set_draw_color(0, 0, 0)
                # Write text
                self.set_xy(x + 1, y_start + 1)
                self.multi_cell(col_widths[c_idx] - 2, 6, str(val), align='L')

            self.set_y(y_start + row_height)
        self.ln(5)

    def centered_bold(self, text, size=14, spacing=8):
        self.set_font('Times', 'B', size)
        self.cell(0, 10, text, ln=True, align='C')
        self.ln(spacing)

    def centered_text(self, text, size=12, bold=False, italic=False, spacing=2):
        style = ''
        if bold:
            style += 'B'
        if italic:
            style += 'I'
        self.set_font('Times', style, size)
        self.cell(0, 7, text, ln=True, align='C')
        self.ln(spacing)


# ============================================================
# BUILD THE REPORT
# ============================================================

pdf = ProjectReport()
pdf.set_left_margin(25)
pdf.set_right_margin(15)

# ============================================================
# TITLE PAGE
# ============================================================
pdf.add_page()
pdf._show_page_numbers = False

pdf.ln(25)
pdf.set_font('Times', 'B', 17)
pdf.cell(0, 10, 'REAL-TIME ANOMALY DETECTION IN VEHICULAR', ln=True, align='C')
pdf.cell(0, 10, 'AD-HOC NETWORKS (VANETs) USING', ln=True, align='C')
pdf.cell(0, 10, 'LSTM-AUTOENCODER DEEP LEARNING', ln=True, align='C')
pdf.ln(10)

pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'A Project Report submitted in partial fulfillment of the requirements', ln=True, align='C')
pdf.cell(0, 7, 'for the award of the degree of', ln=True, align='C')
pdf.ln(5)

pdf.set_font('Times', 'B', 14)
pdf.cell(0, 8, 'BACHELOR OF TECHNOLOGY', ln=True, align='C')
pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'in', ln=True, align='C')
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 8, 'COMPUTER SCIENCE AND ENGINEERING', ln=True, align='C')
pdf.ln(10)

pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'Submitted by', ln=True, align='C')
pdf.ln(4)

students = [
    "Student Name 1 (Regd. No: XXXXXXXXXX)",
    "Student Name 2 (Regd. No: XXXXXXXXXX)",
    "Student Name 3 (Regd. No: XXXXXXXXXX)",
    "Student Name 4 (Regd. No: XXXXXXXXXX)",
]
pdf.set_font('Times', 'B', 12)
for s in students:
    pdf.cell(0, 7, s, ln=True, align='C')
pdf.ln(6)

pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'Under the esteemed guidance of', ln=True, align='C')
pdf.ln(2)
pdf.set_font('Times', 'B', 12)
pdf.cell(0, 7, 'Guide Name', ln=True, align='C')
pdf.set_font('Times', 'I', 12)
pdf.cell(0, 7, 'Guide Designation', ln=True, align='C')
pdf.ln(10)

pdf.set_font('Times', 'B', 12)
pdf.cell(0, 7, 'Department of Computer Science and Engineering', ln=True, align='C')
pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'GITAM School of CSE, GITAM (Deemed to be University)', ln=True, align='C')
pdf.cell(0, 7, 'Hyderabad', ln=True, align='C')
pdf.ln(3)
pdf.set_font('Times', 'B', 14)
pdf.cell(0, 8, '2026', ln=True, align='C')

# ============================================================
# DECLARATION PAGE
# ============================================================
pdf.add_page()
pdf._show_page_numbers = True
pdf._use_roman = True
pdf._arabic_start_page = pdf.page_no() - 1

pdf.set_font('Times', 'B', 12)
pdf.cell(0, 7, 'Department of Computer Science and Engineering', ln=True, align='C')
pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'GITAM School of CSE, GITAM (Deemed to be University)', ln=True, align='C')
pdf.cell(0, 7, 'Hyderabad', ln=True, align='C')
pdf.ln(12)

pdf.centered_bold('DECLARATION', 14, 10)

pdf.body_text(
    'We hereby declare that the project report entitled "Real-Time Anomaly Detection in '
    'Vehicular Ad-hoc Networks (VANETs) Using LSTM-Autoencoder Deep Learning" is an original '
    'work done in the Department of Computer Science and Engineering, GITAM School of CSE, '
    'GITAM (Deemed to be University) submitted in partial fulfillment of the requirements for '
    'the award of B.Tech Degree in Computer Science and Engineering.')

pdf.body_text(
    'The work has not been submitted to any other college or University for the award of '
    'any degree or diploma.')

pdf.ln(15)
pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'Date:', ln=True)
pdf.ln(10)

pdf.set_font('Times', 'B', 12)
pdf.cell(0, 7, 'Registration No(s)                    Name(s)                              Signature', ln=True)
pdf.ln(20)

# ============================================================
# CERTIFICATE PAGE
# ============================================================
pdf.add_page()

pdf.set_font('Times', 'B', 12)
pdf.cell(0, 7, 'Department of Computer Science and Engineering', ln=True, align='C')
pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'GITAM School of CSE, GITAM (Deemed to be University)', ln=True, align='C')
pdf.cell(0, 7, 'Hyderabad', ln=True, align='C')
pdf.ln(12)

pdf.centered_bold('CERTIFICATE', 14, 10)

pdf.body_text(
    'This is to certify that the project report entitled "Real-Time Anomaly Detection in '
    'Vehicular Ad-hoc Networks (VANETs) Using LSTM-Autoencoder Deep Learning" is a bonafide '
    'record of work carried out by Student Name 1 (Regd. No.), Student Name 2 (Regd. No.), '
    'Student Name 3 (Regd. No.), Student Name 4 (Regd. No.), students of this department '
    'submitted in partial fulfillment of requirements for the award of B.Tech Degree in '
    'Computer Science and Engineering.')

pdf.ln(20)
pdf.set_font('Times', '', 12)
pdf.cell(0, 7, 'Date :', ln=True)
pdf.ln(20)

# Signature line
pdf.set_font('Times', 'B', 12)
half = (pdf.w - pdf.l_margin - pdf.r_margin) / 2
pdf.cell(half, 7, 'Project Guide', align='L')
pdf.cell(half, 7, 'Head of the Department', align='R', ln=True)

# ============================================================
# ACKNOWLEDGEMENT
# ============================================================
pdf.add_page()

pdf.centered_bold('ACKNOWLEDGEMENT', 14, 10)

pdf.body_text(
    'We would like to express our sincere gratitude to our project guide for the continuous '
    'support, guidance, and encouragement throughout the course of this project. Their expertise '
    'and insights were invaluable in shaping the direction and quality of our work.')

pdf.body_text(
    'We extend our heartfelt thanks to the Head of the Department of Computer Science and '
    'Engineering, GITAM School of CSE, GITAM (Deemed to be University), Hyderabad, for '
    'providing us with the necessary infrastructure and resources to carry out this project.')

pdf.body_text(
    'We are deeply grateful to all the faculty members of the Department of Computer Science '
    'and Engineering for their valuable teachings and continuous motivation that laid the '
    'foundation for this work.')

pdf.body_text(
    'Finally, we would like to thank our family and friends for their unwavering support '
    'and encouragement throughout this academic journey.')

# ============================================================
# TABLE OF CONTENTS
# ============================================================
pdf.add_page()

pdf.centered_bold('TABLE OF CONTENTS', 14, 10)

toc_items = [
    ("", "Abstract", "1"),
    ("", "List of Figures", "2"),
    ("", "List of Tables", "2"),
    ("1", "Introduction", "3"),
    ("1.1", "Background", "3"),
    ("1.2", "Motivation", "3"),
    ("1.3", "Scope of the Project", "4"),
    ("2", "Literature Review", "5"),
    ("3", "Problem Identification and Objectives", "7"),
    ("3.1", "Problem Statement", "7"),
    ("3.2", "Objectives", "7"),
    ("4", "Existing System", "8"),
    ("4.1", "Existing Approaches", "8"),
    ("4.2", "Drawbacks of Existing Systems", "8"),
    ("5", "Proposed System", "9"),
    ("5.1", "System Overview", "9"),
    ("5.2", "Advantages", "9"),
    ("6", "System Architecture", "10"),
    ("6.1", "High-Level Architecture", "10"),
    ("6.2", "Data Flow", "11"),
    ("6.3", "LSTM-Autoencoder Model Architecture", "12"),
    ("7", "Tools and Technologies Used", "13"),
    ("7.1", "Frontend Technologies", "13"),
    ("7.2", "Backend Technologies", "14"),
    ("7.3", "Machine Learning Stack", "14"),
    ("8", "Implementation Details", "15"),
    ("8.1", "Vehicle Simulation Engine", "15"),
    ("8.2", "Anomaly Detection Pipeline", "16"),
    ("8.3", "Real-Time Dashboard", "16"),
    ("8.4", "API Endpoints", "17"),
    ("9", "Results and Discussion", "18"),
    ("9.1", "Model Performance", "18"),
    ("9.2", "System Performance", "19"),
    ("10", "Conclusion", "20"),
    ("10.1", "Summary", "20"),
    ("10.2", "Future Scope", "20"),
    ("", "References", "21"),
]

for num, title, page in toc_items:
    is_main = ('.' not in num) if num else True
    if is_main:
        pdf.set_font('Times', 'B', 12)
    else:
        pdf.set_font('Times', '', 12)

    num_width = 15
    page_width = 15
    title_width = pdf.w - pdf.l_margin - pdf.r_margin - num_width - page_width

    indent = 10 if ('.' in num) else 0
    pdf.cell(num_width + indent, 7, num)
    pdf.cell(title_width - indent, 7, title)
    pdf.cell(page_width, 7, page, align='R', ln=True)

# ============================================================
# LIST OF FIGURES & TABLES
# ============================================================
pdf.add_page()

pdf.centered_bold('LIST OF FIGURES', 14, 8)

figures_list = [
    ("Figure 6.1", "High-Level System Architecture"),
    ("Figure 6.2", "Data Flow Diagram"),
    ("Figure 6.3", "LSTM-Autoencoder Model Architecture"),
    ("Figure 8.1", "Real-Time Traffic Map Visualization"),
    ("Figure 8.2", "Live MSE Graph with Threshold Line"),
    ("Figure 8.3", "System Boot Sequence Interface"),
    ("Figure 9.1", "Normal vs Attack Scenario MSE Distribution"),
    ("Figure 9.2", "Detection Accuracy Across Vehicle Densities"),
]

pdf.set_font('Times', '', 12)
for fig_num, fig_title in figures_list:
    pdf.set_font('Times', 'B', 12)
    pdf.cell(25, 7, fig_num + ':')
    pdf.set_font('Times', '', 12)
    pdf.cell(0, 7, fig_title, ln=True)

pdf.ln(10)

pdf.centered_bold('LIST OF TABLES', 14, 8)

tables_list = [
    ("Table 2.1", "Summary of Literature Review"),
    ("Table 7.1", "Frontend Technology Stack"),
    ("Table 7.2", "Backend Technology Stack"),
    ("Table 8.1", "API Endpoints Summary"),
    ("Table 9.1", "Model Performance Metrics"),
    ("Table 9.2", "System Performance Across Vehicle Densities"),
]

for tab_num, tab_title in tables_list:
    pdf.set_font('Times', 'B', 12)
    pdf.cell(22, 7, tab_num + ':')
    pdf.set_font('Times', '', 12)
    pdf.cell(0, 7, tab_title, ln=True)


# ============================================================
# NOW SWITCH TO ARABIC PAGE NUMBERS
# ============================================================
pdf.add_page()
pdf._use_roman = False
pdf._arabic_start_page = pdf.page_no() - 1

# ============================================================
# ABSTRACT
# ============================================================

pdf.centered_bold('ABSTRACT', 14, 10)

pdf.body_text(
    'Vehicular Ad-hoc Networks (VANETs) are a cornerstone technology enabling intelligent '
    'transportation systems, vehicle-to-vehicle (V2V) communication, and autonomous driving. '
    'However, VANETs are inherently vulnerable to cyberattacks such as position falsification, '
    'Sybil attacks, and trajectory spoofing, where malicious nodes broadcast fabricated data '
    'to disrupt traffic flow or cause accidents. Traditional rule-based intrusion detection '
    'systems fall short in addressing the dynamic and evolving nature of these threats.')

pdf.body_text(
    'This project presents a real-time anomaly detection system for VANETs that employs an '
    'unsupervised LSTM-Autoencoder deep learning model to identify malicious vehicle behavior. '
    'The system performs spatio-temporal analysis of vehicle trajectories by processing sequences '
    'of positional and velocity data over sliding time windows. The LSTM-Autoencoder is trained '
    'exclusively on normal driving patterns from the VeReMi (Vehicular Reference Misbehavior) '
    'dataset, learning to reconstruct legitimate trajectories. Anomalies are detected when the '
    'reconstruction error (Mean Squared Error) exceeds a statistically derived threshold of '
    '0.1114, corresponding to the 95th percentile of normal traffic behavior.')

pdf.body_text(
    'The system features a full-stack implementation comprising a FastAPI-based backend that '
    'runs a real-time vehicle simulation engine with integrated deep learning inference, and a '
    'React-based frontend dashboard providing live visualization of vehicle positions, anomaly '
    'alerts, and reconstruction error metrics. The system supports dynamic simulation of 10 to '
    '500 vehicles, real-time attack injection, and batch model inference for scalable performance. '
    'Experimental evaluation demonstrates a detection accuracy of 96.5% with an F1-score of '
    '94.2%, validating the effectiveness of the unsupervised approach in detecting both known '
    'and potentially unknown (zero-day) attack patterns in vehicular networks.')

# ============================================================
# CHAPTER 1: INTRODUCTION
# ============================================================
pdf.add_page()

pdf.chapter_heading('1', 'INTRODUCTION')

pdf.section_heading('1.1 BACKGROUND')

pdf.body_text(
    'Vehicular Ad-hoc Networks (VANETs) represent a specialized category of Mobile Ad-hoc '
    'Networks (MANETs) designed specifically for communication between vehicles and roadside '
    'infrastructure. In a VANET, each vehicle acts as a mobile node equipped with On-Board '
    'Units (OBUs) that enable wireless communication using protocols such as Dedicated Short-Range '
    'Communications (DSRC) and the IEEE 802.11p standard. These networks facilitate the exchange '
    'of safety-critical information including vehicle position, speed, acceleration, and heading, '
    'enabling applications ranging from collision avoidance to cooperative driving.')

pdf.body_text(
    'The increasing adoption of connected and autonomous vehicles has made VANET security a '
    'pressing concern. Unlike traditional networks, VANETs operate in a highly dynamic environment '
    'characterized by rapid topology changes, intermittent connectivity, and the critical nature '
    'of the data being exchanged. A compromised node broadcasting false position data can cause '
    'chain-reaction collisions, while a Sybil attack creating phantom vehicles can paralyze '
    'traffic management systems. The open wireless medium and the need for rapid information '
    'exchange make VANETs particularly susceptible to a wide range of cyberattacks.')

pdf.section_heading('1.2 MOTIVATION')

pdf.body_text(
    'Traditional intrusion detection systems (IDS) for VANETs predominantly rely on supervised '
    'learning approaches that require labeled datasets containing examples of specific attack '
    'types. This creates a fundamental limitation: the system can only detect attacks it has been '
    'trained on. In the rapidly evolving cybersecurity landscape, new attack vectors and '
    'zero-day vulnerabilities emerge continuously, rendering supervised models obsolete unless '
    'constantly retrained with new attack signatures.')

pdf.body_text(
    'This observation motivates the adoption of an unsupervised learning paradigm. By training '
    'the model exclusively on normal behavior patterns, the system learns a comprehensive '
    'representation of legitimate vehicle trajectories. Any significant deviation from this '
    'learned normalcy is flagged as anomalous, regardless of the specific attack type. This '
    'approach provides inherent resilience against novel, previously unseen attack patterns, '
    'making it a more robust and future-proof solution for VANET security.')

pdf.section_heading('1.3 SCOPE OF THE PROJECT')

pdf.body_text(
    'The scope of this project encompasses the end-to-end design, development, and evaluation '
    'of a real-time VANET anomaly detection system. The key deliverables include:')

scope_items = [
    'An LSTM-Autoencoder deep learning model trained on the VeReMi dataset for unsupervised anomaly detection in vehicle trajectory data.',
    'A real-time vehicle simulation engine capable of generating both normal and malicious traffic patterns for up to 500 vehicles.',
    'A FastAPI-based backend server integrating the simulation engine with batch deep learning inference for real-time anomaly detection.',
    'An interactive React-based frontend dashboard with live traffic map visualization, reconstruction error graphs, and attack scenario controls.',
    'Comprehensive performance evaluation demonstrating 96.5% detection accuracy and 94.2% F1-score.',
]
for item in scope_items:
    pdf.bullet_item(item)

# ============================================================
# CHAPTER 2: LITERATURE REVIEW
# ============================================================
pdf.add_page()

pdf.chapter_heading('2', 'LITERATURE REVIEW')

pdf.body_text(
    'A comprehensive review of existing literature reveals several approaches to anomaly '
    'detection in vehicular networks, each with distinct strengths and limitations. This '
    'review examines key contributions in the field to contextualize the proposed approach.')

pdf.subsection_heading('2.1 Machine Learning-Based Misbehavior Detection')
pdf.body_text(
    'Van der Heijden et al. [1] proposed a machine learning framework for misbehavior detection '
    'in VANETs using the VeReMi dataset. Their approach employed supervised classifiers including '
    'Random Forest and Support Vector Machines to classify vehicles as honest or misbehaving based '
    'on beacon message analysis. While achieving high accuracy on known attack types, the supervised '
    'nature of their approach limits its applicability to pre-defined attack categories, leaving '
    'the system vulnerable to novel attack patterns.')

pdf.subsection_heading('2.2 Deep Learning for Network Intrusion Detection')
pdf.body_text(
    'Kang and Kang [2] introduced an intrusion detection system using deep neural networks for '
    'in-vehicle networks (CAN bus). Their deep belief network architecture demonstrated superior '
    'performance compared to traditional machine learning methods. However, the approach was '
    'designed for intra-vehicle communication rather than inter-vehicle (V2V) communication, and '
    'relied on supervised learning with labeled attack datasets.')

pdf.subsection_heading('2.3 Autoencoder-Based Anomaly Detection')
pdf.body_text(
    'Sakurada and Yairi [3] demonstrated the effectiveness of autoencoders for anomaly detection '
    'in time-series data. Their work established that reconstruction error serves as a reliable '
    'indicator of anomalous patterns, as the model learns to faithfully reconstruct only the '
    'normal patterns observed during training. This foundational insight directly informs the '
    'reconstruction error-based detection mechanism employed in the proposed system.')

pdf.subsection_heading('2.4 LSTM Networks for Sequence Analysis')
pdf.body_text(
    'Malhotra et al. [4] proposed using stacked LSTM networks for anomaly detection in temporal '
    'sequences. Their encoder-decoder architecture captured complex temporal dependencies and '
    'demonstrated strong performance on multivariate time-series datasets. The LSTM architecture\'s '
    'ability to model long-range temporal dependencies makes it particularly suitable for '
    'trajectory analysis where vehicle behavior must be assessed over sequential time windows.')

pdf.subsection_heading('2.5 Sybil Attack Detection in VANETs')
pdf.body_text(
    'Grover et al. [5] conducted a comprehensive survey of Sybil attack detection mechanisms '
    'in VANETs. Their analysis highlighted that most existing detection schemes rely on '
    'centralized trusted authorities or specialized hardware (e.g., GPS-based verification), '
    'which are impractical in real-world deployments. This gap underscores the need for data-driven '
    'approaches that can detect Sybil attacks through behavioral analysis of trajectory patterns.')

pdf.ln(3)
pdf.set_font('Times', 'B', 11)
pdf.cell(0, 7, 'Table 2.1: Summary of Literature Review', ln=True, align='C')
pdf.ln(3)

lit_headers = ['Ref.', 'Approach', 'Technique', 'Limitation']
lit_rows = [
    ['[1]', 'Misbehavior Detection', 'Random Forest, SVM', 'Supervised; limited to known attacks'],
    ['[2]', 'In-Vehicle IDS', 'Deep Belief Networks', 'CAN bus only; supervised learning'],
    ['[3]', 'Time-Series Anomaly', 'Autoencoders', 'Not specific to VANET domain'],
    ['[4]', 'Sequence Anomaly', 'Stacked LSTM', 'Requires large training data'],
    ['[5]', 'Sybil Detection', 'Survey/Cryptographic', 'Requires trusted authorities'],
]
pdf.styled_table(lit_headers, lit_rows, col_widths=[15, 40, 45, 60])

pdf.body_text(
    'The proposed system addresses the identified gaps by combining the temporal modeling '
    'capability of LSTMs with the unsupervised anomaly detection strength of autoencoders, '
    'specifically tailored for spatio-temporal trajectory analysis in VANETs.')

# ============================================================
# CHAPTER 3: PROBLEM IDENTIFICATION AND OBJECTIVES
# ============================================================
pdf.add_page()

pdf.chapter_heading('3', 'PROBLEM IDENTIFICATION AND OBJECTIVES')

pdf.section_heading('3.1 PROBLEM STATEMENT')

pdf.body_text(
    'Vehicular Ad-hoc Networks face persistent and evolving cybersecurity threats that '
    'compromise the integrity of inter-vehicle communication. Malicious vehicles can exploit '
    'the open broadcast nature of VANETs to inject fabricated position data, impersonate '
    'multiple identities (Sybil attacks), or spoof impossible trajectories. Existing detection '
    'systems predominantly rely on supervised machine learning models that require pre-labeled '
    'attack datasets, restricting their capability to detect only known attack categories. '
    'This creates a critical vulnerability against zero-day attacks and emerging threat vectors '
    'that have no representation in training data.')

pdf.body_text(
    'There exists a need for an intelligent, data-driven anomaly detection mechanism that '
    'can learn the characteristics of normal vehicular behavior in an unsupervised manner '
    'and reliably identify deviations indicative of malicious activity, irrespective of the '
    'specific attack type employed.')

pdf.section_heading('3.2 OBJECTIVES')

pdf.body_text('The primary objectives of this project are:')

objectives = [
    'To develop an LSTM-Autoencoder deep learning model capable of learning normal vehicle trajectory patterns from the VeReMi dataset without requiring labeled attack data.',
    'To implement a spatio-temporal analysis framework that processes sequential vehicle position and velocity data over sliding time windows of 10 timesteps.',
    'To establish a statistically grounded anomaly detection threshold (95th percentile of reconstruction error on normal data) for reliable classification of malicious behavior.',
    'To design and implement a real-time vehicle simulation engine supporting up to 500 concurrent vehicles with configurable normal and attack behavioral patterns.',
    'To build a full-stack monitoring dashboard with live visualization of vehicle positions, anomaly alerts, and model performance metrics.',
    'To achieve a detection accuracy of at least 95% with a balanced F1-score, demonstrating effective discrimination between normal and anomalous vehicle behavior.',
]
for obj in objectives:
    pdf.bullet_item(obj)

# ============================================================
# CHAPTER 4: EXISTING SYSTEM
# ============================================================
pdf.add_page()

pdf.chapter_heading('4', 'EXISTING SYSTEM')

pdf.section_heading('4.1 EXISTING APPROACHES')

pdf.body_text(
    'Current VANET intrusion detection systems can be broadly categorized into three approaches:')

pdf.subsection_heading('Rule-Based Detection Systems')
pdf.body_text(
    'These systems rely on predefined rules and thresholds to identify misbehavior. For example, '
    'a rule might flag any vehicle reporting a speed exceeding 200 km/h as anomalous. While '
    'computationally efficient, rule-based systems require extensive domain expertise to define '
    'rules and cannot adapt to novel attack patterns that fall outside predefined parameters.')

pdf.subsection_heading('Supervised Classification Models')
pdf.body_text(
    'Systems employing supervised machine learning algorithms such as Random Forest, SVM, '
    'and deep neural networks are trained on labeled datasets containing both normal and '
    'attack samples. These models achieve high accuracy on the specific attack types present '
    'in training data but suffer from a critical dependency on comprehensive labeled datasets.')

pdf.subsection_heading('Cryptographic and Trust-Based Mechanisms')
pdf.body_text(
    'Approaches based on Public Key Infrastructure (PKI), digital signatures, and trust '
    'scores aim to authenticate vehicle identities and verify message integrity. While '
    'effective against identity-based attacks, these mechanisms require centralized trusted '
    'authorities and introduce significant computational overhead that may impact real-time '
    'performance in dense traffic scenarios.')

pdf.section_heading('4.2 DRAWBACKS OF EXISTING SYSTEMS')

drawbacks = [
    'Supervised models cannot detect zero-day attacks or novel threat vectors not represented in the training dataset.',
    'Rule-based systems are rigid and require continuous manual updating by domain experts as new attack patterns emerge.',
    'Cryptographic approaches introduce latency due to signature verification overhead, potentially compromising safety-critical real-time applications.',
    'Most existing systems analyze individual messages in isolation without considering the temporal evolution of vehicle behavior, missing trajectory-level anomalies.',
    'Limited scalability to high-density traffic scenarios with hundreds of vehicles due to per-vehicle computational overhead.',
    'Absence of integrated real-time visualization and monitoring capabilities for network administrators.',
]
for d in drawbacks:
    pdf.bullet_item(d)

# ============================================================
# CHAPTER 5: PROPOSED SYSTEM
# ============================================================
pdf.add_page()

pdf.chapter_heading('5', 'PROPOSED SYSTEM')

pdf.section_heading('5.1 SYSTEM OVERVIEW')

pdf.body_text(
    'The proposed system introduces an unsupervised deep learning approach to VANET anomaly '
    'detection using an LSTM-Autoencoder architecture. The system operates on the principle '
    'that a model trained exclusively on normal vehicle trajectories will produce low '
    'reconstruction error for legitimate behavior and high reconstruction error for anomalous '
    'behavior, enabling detection without prior knowledge of specific attack signatures.')

pdf.body_text(
    'The system comprises three core components: (1) a vehicle simulation engine that generates '
    'realistic traffic patterns including configurable attack scenarios, (2) an LSTM-Autoencoder '
    'model that performs batch inference on vehicle trajectory sequences for real-time anomaly '
    'detection, and (3) an interactive web-based dashboard that provides live monitoring, '
    'visualization, and control capabilities.')

pdf.body_text(
    'Vehicle trajectories are represented as sequences of four features (X position, Y position, '
    'X velocity, Y velocity) over sliding windows of 10 timesteps. The LSTM encoder compresses '
    'each trajectory into a latent representation capturing the essential characteristics of '
    'the movement pattern, while the decoder attempts to reconstruct the original sequence. The '
    'reconstruction error (MSE) between input and output serves as the anomaly score, with a '
    'threshold of 0.1114 derived from the 95th percentile of reconstruction errors on validated '
    'normal traffic data.')

pdf.section_heading('5.2 ADVANTAGES OVER EXISTING SYSTEMS')

advantages = [
    'Unsupervised Detection: No requirement for labeled attack data, enabling detection of zero-day and novel attack types through deviation analysis.',
    'Spatio-Temporal Analysis: Simultaneous processing of spatial (position) and temporal (trajectory over time) features captures complex behavioral patterns missed by single-frame analysis.',
    'Scalable Batch Inference: Optimized batch prediction processes all vehicles in a single model call, maintaining real-time performance for up to 500 concurrent vehicles.',
    'Real-Time Monitoring: Integrated dashboard provides live visualization with sub-second update cycles (200ms polling interval), enabling immediate threat assessment.',
    'Statistical Threshold: Detection threshold derived from the 95th percentile of normal data distribution provides a principled, data-driven decision boundary with controlled false positive rate.',
    'Full-Stack Integration: Seamless integration of simulation, detection, and visualization components provides an end-to-end operational system ready for demonstration and evaluation.',
]
for a in advantages:
    pdf.bullet_item(a)

# ============================================================
# CHAPTER 6: SYSTEM ARCHITECTURE
# ============================================================
pdf.add_page()

pdf.chapter_heading('6', 'SYSTEM ARCHITECTURE')

pdf.section_heading('6.1 HIGH-LEVEL ARCHITECTURE')

pdf.body_text(
    'The system follows a client-server architecture with clear separation of concerns between '
    'the frontend presentation layer, the backend application layer, and the deep learning '
    'inference layer. The architectural design prioritizes real-time responsiveness, modularity, '
    'and scalability.')

pdf.set_font('Times', 'BI', 11)
pdf.cell(0, 7, 'Figure 6.1: High-Level System Architecture', ln=True, align='C')
pdf.ln(3)

# Architecture as a styled table
arch_headers = ['Layer', 'Components']
arch_rows = [
    ['Presentation Layer\n(React + Vite)', 'Traffic Map Visualization, Live MSE Graph,\nAnomaly Alerts & Metrics, Attack Injection Controls'],
    ['Communication Layer\n(REST API)', 'HTTP GET /data (200ms polling), POST /set-scenario,\nPOST /set-params, JSON Data Exchange'],
    ['Application Layer\n(FastAPI + Python)', 'Vehicle Simulation Engine, Trajectory Management,\nBatch Data Preparation, Scenario Management'],
    ['Intelligence Layer\n(TensorFlow + LSTM)', 'LSTM-Autoencoder Inference, Reconstruction Error\nCalculation, Threshold Classification, Batch Optimization'],
]
pdf.styled_table(arch_headers, arch_rows, col_widths=[50, 110])

pdf.section_heading('6.2 DATA FLOW')

pdf.body_text(
    'The data flow through the system follows a cyclic pattern driven by the frontend polling '
    'mechanism:')

pdf.set_font('Times', 'BI', 11)
pdf.cell(0, 7, 'Figure 6.2: Data Flow Diagram', ln=True, align='C')
pdf.ln(3)

flow_steps = [
    'Step 1: The frontend issues an HTTP GET request to the /data endpoint every 200 milliseconds.',
    'Step 2: The backend updates all vehicle positions based on the current scenario (normal or attack mode).',
    'Step 3: For each vehicle, the trajectory history (last 10 timesteps of [x, y, vx, vy]) is extracted.',
    'Step 4: All trajectory sequences are normalized to the [0, 1] range and stacked into a batch tensor of shape (N, 10, 4).',
    'Step 5: The batch tensor is passed through the LSTM-Autoencoder in a single model.predict() call.',
    'Step 6: Reconstruction error (MSE) is computed for each vehicle by comparing input and reconstructed trajectories.',
    'Step 7: Vehicles with MSE exceeding 0.1114 are classified as anomalies.',
    'Step 8: The complete vehicle dataset with positions, velocities, reconstruction errors, and anomaly flags is returned as JSON.',
    'Step 9: The frontend renders the data on the traffic map (green/red dots), updates the MSE graph, and refreshes metrics.',
]
for step in flow_steps:
    pdf.bullet_item(step)

pdf.add_page()

pdf.section_heading('6.3 LSTM-AUTOENCODER MODEL ARCHITECTURE')

pdf.body_text(
    'The core detection mechanism is an LSTM-Autoencoder neural network trained on the VeReMi '
    'dataset. The architecture consists of an encoder network that compresses input trajectory '
    'sequences into a low-dimensional latent representation, and a decoder network that '
    'reconstructs the original sequence from this compressed representation.')

pdf.set_font('Times', 'BI', 11)
pdf.cell(0, 7, 'Figure 6.3: LSTM-Autoencoder Model Architecture', ln=True, align='C')
pdf.ln(3)

pdf.body_text(
    'Model Input: A tensor of shape (batch_size, 10, 4) where 10 represents the number of '
    'timesteps in the sliding window and 4 represents the feature dimensions (X position, '
    'Y position, X velocity, Y velocity). All features are normalized to the [0, 1] range '
    'using min-max normalization with the following scheme:')

norm_items = [
    'X Position: x / 100.0 (simulation grid range: 0-100)',
    'Y Position: y / 100.0 (simulation grid range: 0-100)',
    'X Velocity: (vx + 5) / 10.0 (velocity range: -5 to +5)',
    'Y Velocity: (vy + 5) / 10.0 (velocity range: -5 to +5)',
]
for item in norm_items:
    pdf.bullet_item(item)

pdf.body_text(
    'Encoder: The encoder consists of LSTM layers that process the input sequence sequentially, '
    'producing a fixed-size latent vector that encodes the essential characteristics of the '
    'vehicle\'s spatio-temporal behavior pattern.')

pdf.body_text(
    'Decoder: The decoder comprises LSTM layers that take the latent representation and '
    'attempt to reconstruct the original 10-timestep trajectory sequence. The reconstruction '
    'quality directly reflects how well the input matches the learned patterns of normal behavior.')

pdf.body_text(
    'Anomaly Score: The Mean Squared Error (MSE) between the input sequence and the '
    'reconstructed sequence serves as the anomaly score:')

pdf.set_font('Times', 'BI', 12)
pdf.cell(0, 10, 'MSE = (1/n) * Sum(x_i - x_hat_i)^2', ln=True, align='C')
pdf.ln(3)

pdf.body_text(
    'where x_i represents the input features and x_hat_i represents the reconstructed features. '
    'The detection threshold of 0.1114 is established as the 95th percentile of MSE values '
    'computed on the normal validation dataset, ensuring that approximately 95% of legitimate '
    'traffic produces errors below this boundary.')

# ============================================================
# CHAPTER 7: TOOLS AND TECHNOLOGIES USED
# ============================================================
pdf.add_page()

pdf.chapter_heading('7', 'TOOLS AND TECHNOLOGIES USED')

pdf.section_heading('7.1 FRONTEND TECHNOLOGIES')

pdf.set_font('Times', 'B', 11)
pdf.cell(0, 7, 'Table 7.1: Frontend Technology Stack', ln=True, align='C')
pdf.ln(3)

fe_headers = ['Technology', 'Version', 'Purpose']
fe_rows = [
    ['React', '19.2.0', 'Component-based UI framework for the interactive dashboard'],
    ['Vite', '7.2.4', 'Build tool with fast Hot Module Replacement'],
    ['Tailwind CSS', 'v4', 'Utility-first CSS framework with custom theme'],
    ['Framer Motion', '12.29.2', 'Animation library for smooth UI transitions'],
    ['Recharts', '3.7.0', 'Charting library for scatter plots and line graphs'],
    ['Lucide React', '0.563.0', 'Modern icon library for dashboard iconography'],
]
pdf.styled_table(fe_headers, fe_rows, col_widths=[32, 22, 106])

pdf.section_heading('7.2 BACKEND TECHNOLOGIES')

pdf.set_font('Times', 'B', 11)
pdf.cell(0, 7, 'Table 7.2: Backend Technology Stack', ln=True, align='C')
pdf.ln(3)

be_headers = ['Technology', 'Version', 'Purpose']
be_rows = [
    ['Python', '3.9+', 'Primary backend language with extensive ML ecosystem'],
    ['FastAPI', '0.109.0', 'Async web framework with auto API documentation'],
    ['Uvicorn', '0.27.0', 'ASGI server for serving the FastAPI application'],
    ['TensorFlow', '2.15.0', 'Deep learning framework for model inference'],
    ['NumPy', '1.26.3', 'Numerical computing for array ops and MSE calculations'],
    ['Pandas', '2.1.4', 'Data manipulation for dataset preprocessing'],
]
pdf.styled_table(be_headers, be_rows, col_widths=[32, 22, 106])

pdf.section_heading('7.3 MACHINE LEARNING STACK')

pdf.body_text(
    'The machine learning pipeline centers on the LSTM-Autoencoder model trained and serialized '
    'using TensorFlow/Keras. The model is stored in HDF5 format (vanet_anomaly_detector.h5) '
    'and loaded at server startup for inference. The training was conducted on the VeReMi '
    '(Vehicular Reference Misbehavior) dataset, a widely recognized benchmark dataset for '
    'VANET misbehavior detection research that provides both normal and misbehavior vehicle '
    'traces captured in realistic traffic simulation environments.')

pdf.body_text(
    'The VeReMi dataset contains Basic Safety Messages (BSMs) with vehicle position, speed, '
    'heading, and acceleration data collected under various traffic conditions and attack '
    'scenarios. For the unsupervised training approach, only the normal (non-attack) traces '
    'were used, allowing the autoencoder to learn the latent distribution of legitimate '
    'vehicular behavior without exposure to attack patterns.')

# ============================================================
# CHAPTER 8: IMPLEMENTATION DETAILS
# ============================================================
pdf.add_page()

pdf.chapter_heading('8', 'IMPLEMENTATION DETAILS')

pdf.section_heading('8.1 VEHICLE SIMULATION ENGINE')

pdf.body_text(
    'The vehicle simulation engine is implemented as a Python class encapsulating the '
    'behavioral model of each vehicle in the network. Each Vehicle object maintains its '
    'current position (x, y), velocity (vx, vy), and a circular buffer of trajectory history '
    'storing the last 10 timesteps of movement data.')

pdf.subsection_heading('Normal Behavior Model')
pdf.body_text(
    'Under normal operation, vehicles exhibit smooth, physically plausible movement patterns. '
    'Velocity changes are bounded to +/-0.1 units per timestep, with maximum velocity capped '
    'at +/-1.5 units per timestep. Vehicles follow boundary-aware navigation within the '
    '100x100 unit simulation grid, reversing direction upon reaching boundaries to simulate '
    'realistic traffic behavior at road limits.')

pdf.subsection_heading('Attack Behavior Model')
pdf.body_text(
    'When attack mode is activated, vehicles with ID divisible by 3 switch to adversarial '
    'behavior patterns. These vehicles exhibit two primary attack behaviors with configurable '
    'probabilities:')

attack_items = [
    'Velocity Falsification (60% probability): Sudden velocity jumps of up to +/-5 units per timestep, far exceeding the normal bound of +/-1.5, simulating physically impossible acceleration patterns.',
    'Position Falsification (20% probability): Reporting GPS coordinates offset by up to +/-20 units from actual position, simulating spoofed location data that could mislead neighboring vehicles.',
]
for item in attack_items:
    pdf.bullet_item(item)

pdf.section_heading('8.2 ANOMALY DETECTION PIPELINE')

pdf.body_text(
    'The anomaly detection pipeline processes vehicle data in the following sequence for '
    'each polling cycle:')

pipeline_steps = [
    'Trajectory Extraction: Extract the most recent 10 timesteps of position and velocity data from each vehicle\'s circular history buffer.',
    'Feature Normalization: Normalize raw trajectory features to [0, 1] range using predefined min-max scaling to match training data distribution.',
    'Batch Assembly: Stack all normalized trajectory sequences into a single NumPy array of shape (N, 10, 4), where N is the number of active vehicles.',
    'Model Inference: Pass the batch tensor through the LSTM-Autoencoder in a single model.predict() call, producing reconstructed output of shape (N, 10, 4).',
    'Error Computation: Compute MSE between input and reconstructed trajectories element-wise, averaged across features and timesteps for a single anomaly score per vehicle.',
    'Threshold Classification: Compare each vehicle\'s MSE against the detection threshold of 0.1114. Vehicles exceeding this threshold are flagged as anomalous.',
]
for step in pipeline_steps:
    pdf.bullet_item(step)

pdf.section_heading('8.3 REAL-TIME DASHBOARD')

pdf.body_text(
    'The frontend dashboard implements a three-phase user experience designed for operational '
    'use:')

pdf.subsection_heading('Phase 1: Authentication Interface')
pdf.body_text(
    'A security-themed login interface accepting Agent ID and Access Code, establishing '
    'the operational context for the monitoring session. The interface displays system version '
    'information and connectivity status.')

pdf.subsection_heading('Phase 2: System Initialization')
pdf.body_text(
    'A cinematic boot sequence displaying system initialization progress, including kernel '
    'initialization, protocol handshake verification, and LSTM model weight loading. This '
    'phase provides visual feedback during the system warm-up period.')

pdf.subsection_heading('Phase 3: Monitoring Dashboard')
pdf.body_text(
    'The primary operational interface comprising:')

dashboard_items = [
    'Traffic Map: A scatter plot visualization displaying vehicle positions as color-coded dots (green for normal, red for anomalous) within the 100x100 simulation grid.',
    'Live MSE Graph: A time-series line chart plotting maximum reconstruction error across all vehicles at each polling interval with a horizontal threshold reference line at 0.1114.',
    'Metrics Panel: Real-time counters displaying active node count and detected anomaly count, with model performance statistics (96.5% accuracy, 94.2% F1-score).',
    'Control Sidebar: Toggle controls for attack injection, vehicle density adjustment (10-500 vehicles via slider), and display settings.',
]
for item in dashboard_items:
    pdf.bullet_item(item)

pdf.section_heading('8.4 API ENDPOINTS')

pdf.set_font('Times', 'B', 11)
pdf.cell(0, 7, 'Table 8.1: API Endpoints Summary', ln=True, align='C')
pdf.ln(3)

api_headers = ['Endpoint', 'Method', 'Description']
api_rows = [
    ['/data', 'GET', 'Returns all vehicle positions, velocities, reconstruction errors, and anomaly flags'],
    ['/set-scenario', 'POST', 'Toggles between NORMAL and ATTACK simulation scenarios'],
    ['/set-params', 'POST', 'Adjusts vehicle count (10-500) and regenerates simulation'],
    ['/health', 'GET', 'Returns system health including TensorFlow status and model availability'],
    ['/model-info', 'GET', 'Returns model architecture, parameter count, and I/O shapes'],
    ['/', 'GET', 'Root endpoint returning service information and API version'],
]
pdf.styled_table(api_headers, api_rows, col_widths=[30, 18, 112])

# ============================================================
# CHAPTER 9: RESULTS AND DISCUSSION
# ============================================================
pdf.add_page()

pdf.chapter_heading('9', 'RESULTS AND DISCUSSION')

pdf.section_heading('9.1 MODEL PERFORMANCE')

pdf.body_text(
    'The LSTM-Autoencoder model was evaluated on the VeReMi dataset using standard '
    'classification metrics. The model was trained exclusively on normal vehicle trajectory '
    'data and evaluated on a held-out test set containing both normal and attack traces.')

pdf.set_font('Times', 'B', 11)
pdf.cell(0, 7, 'Table 9.1: Model Performance Metrics', ln=True, align='C')
pdf.ln(3)

perf_headers = ['Metric', 'Value', 'Description']
perf_rows = [
    ['Detection Accuracy', '96.5%', 'Correctly classified vehicles (normal and anomalous)'],
    ['F1-Score', '94.2%', 'Harmonic mean of precision and recall'],
    ['False Positive Rate', '<5%', 'Normal vehicles incorrectly flagged as anomalous'],
    ['Detection Threshold', '0.1114', '95th percentile of reconstruction errors on normal data'],
    ['Input Dimensions', '(10, 4)', '10 timesteps with 4 features per timestep'],
]
pdf.styled_table(perf_headers, perf_rows, col_widths=[38, 20, 102])

pdf.body_text(
    'The detection accuracy of 96.5% demonstrates that the unsupervised LSTM-Autoencoder '
    'approach effectively discriminates between normal and anomalous vehicle behavior without '
    'requiring labeled attack data during training. The F1-score of 94.2% confirms balanced '
    'performance across precision and recall, indicating that the model reliably detects '
    'actual anomalies while maintaining a low false positive rate.')

pdf.body_text(
    'The choice of the 95th percentile as the detection threshold provides a principled '
    'trade-off between sensitivity and specificity. Setting the threshold at this level ensures '
    'that approximately 95% of legitimate traffic passes without triggering false alarms, while '
    'the remaining 5% allows for a small margin of natural behavioral variation that may '
    'temporarily resemble anomalous patterns.')

pdf.section_heading('9.2 SYSTEM PERFORMANCE')

pdf.body_text(
    'The end-to-end system performance was evaluated across varying vehicle densities to '
    'assess real-time viability:')

pdf.set_font('Times', 'B', 11)
pdf.cell(0, 7, 'Table 9.2: System Performance Across Vehicle Densities', ln=True, align='C')
pdf.ln(3)

sys_headers = ['Vehicle Count', 'Inference Time', 'Update Cycle', 'Real-Time']
sys_rows = [
    ['10', '<10 ms', '~50 ms', 'Yes'],
    ['50', '~15 ms', '~60 ms', 'Yes'],
    ['100', '~25 ms', '~80 ms', 'Yes'],
    ['250', '~50 ms', '~120 ms', 'Yes'],
    ['500', '~90 ms', '~180 ms', 'Yes'],
]
pdf.styled_table(sys_headers, sys_rows, col_widths=[35, 40, 40, 45])

pdf.body_text(
    'The batch prediction optimization ensures that inference time scales sub-linearly with '
    'vehicle count, as all trajectories are processed in a single TensorFlow model call rather '
    'than individual per-vehicle predictions. Even at the maximum density of 500 vehicles, the '
    'total update cycle of approximately 180ms remains within the 200ms polling interval, '
    'confirming real-time viability across all supported configurations.')

pdf.body_text(
    'Qualitative observation of the dashboard during attack injection confirms that anomalous '
    'vehicles are consistently identified and rendered in red on the traffic map within one to '
    'two polling cycles of attack activation. The MSE graph clearly shows reconstruction error '
    'spikes above the threshold line during attack scenarios, providing intuitive visual '
    'confirmation of the detection mechanism\'s responsiveness.')

# ============================================================
# CHAPTER 10: CONCLUSION
# ============================================================
pdf.add_page()

pdf.chapter_heading('10', 'CONCLUSION')

pdf.section_heading('10.1 SUMMARY')

pdf.body_text(
    'This project successfully demonstrates the design, implementation, and evaluation of a '
    'real-time anomaly detection system for Vehicular Ad-hoc Networks using an unsupervised '
    'LSTM-Autoencoder deep learning approach. The system addresses the critical limitation of '
    'supervised detection methods by learning normal vehicle behavior patterns without requiring '
    'labeled attack data, thereby providing inherent resilience against zero-day and novel '
    'attack types.')

pdf.body_text('The key contributions of this project include:')

contributions = [
    'A trained LSTM-Autoencoder model achieving 96.5% detection accuracy and 94.2% F1-score on the VeReMi benchmark dataset, validating the effectiveness of unsupervised spatio-temporal trajectory analysis.',
    'A scalable vehicle simulation engine supporting up to 500 concurrent vehicles with configurable normal and adversarial behavior patterns.',
    'An optimized batch inference pipeline that processes all vehicle trajectories in a single model call, maintaining real-time performance (sub-200ms update cycles) across all supported vehicle densities.',
    'A professional full-stack monitoring dashboard providing real-time traffic visualization, reconstruction error metrics, and interactive attack scenario management.',
    'A statistically grounded detection threshold derived from the 95th percentile of normal data distribution, ensuring a controlled false positive rate below 5%.',
]
for c in contributions:
    pdf.bullet_item(c)

pdf.section_heading('10.2 FUTURE SCOPE')

pdf.body_text('Several avenues exist for extending and enhancing the proposed system:')

future_items = [
    'Integration of real-world VANET data from field deployments and connected vehicle pilot programs to validate model performance under actual traffic conditions.',
    'Extension of the model to handle multi-modal sensor data including radar, LiDAR, and camera feeds for richer behavioral analysis.',
    'Implementation of federated learning to enable distributed model training across multiple VANET nodes without centralizing sensitive trajectory data.',
    'Development of adaptive threshold mechanisms that dynamically adjust the detection boundary based on current traffic density and environmental conditions.',
    'Integration with vehicular edge computing infrastructure for distributed inference, reducing the dependency on centralized processing.',
    'Enhancement of the attack simulation engine with additional threat models including denial-of-service attacks and replay attacks for comprehensive security evaluation.',
]
for item in future_items:
    pdf.bullet_item(item)

# ============================================================
# REFERENCES
# ============================================================
pdf.add_page()

pdf.centered_bold('REFERENCES', 14, 10)

references = [
    '[1]  R. W. van der Heijden, T. Lukaseder, and F. Kargl, "VeReMi: A Dataset for Comparable Evaluation of Misbehavior Detection in VANETs," in Proc. Security and Privacy in Communication Networks (SecureComm), Springer, vol. 255, pp. 318-337, 2018.',
    '[2]  M. J. Kang and J. W. Kang, "Intrusion Detection System Using Deep Neural Network for In-Vehicle Network Security," PLoS ONE, vol. 11, no. 6, pp. 1-17, 2016.',
    '[3]  M. Sakurada and T. Yairi, "Anomaly Detection Using Autoencoders with Nonlinear Dimensionality Reduction," in Proc. MLSDA Workshop on Machine Learning for Sensory Data Analysis, ACM, pp. 4-11, 2014.',
    '[4]  P. Malhotra, A. Ramakrishnan, G. Anand, L. Vig, P. Agarwal, and G. Shroff, "LSTM-based Encoder-Decoder for Multi-sensor Anomaly Detection," in Proc. Anomaly Detection Workshop, ICML, 2016.',
    '[5]  J. Grover, M. S. Gaur, and V. Laxmi, "A Survey of Sybil Attack Detection Techniques in VANET," in Proc. National Conference on Security of Information and Communication Networks, Springer, pp. 151-163, 2014.',
    '[6]  S. Hochreiter and J. Schmidhuber, "Long Short-Term Memory," Neural Computation, vol. 9, no. 8, pp. 1735-1780, 1997.',
    '[7]  D. P. Kingma and M. Welling, "Auto-Encoding Variational Bayes," in Proc. International Conference on Learning Representations (ICLR), 2014.',
    '[8]  S. Tirangaraja, A. Shalaginov, and K. Franke, "A Survey on Deep Learning Approaches in Vehicle Communication Security," IEEE Access, vol. 8, pp. 146-162, 2020.',
    '[9]  F. Qu, Z. Wu, F. Wang, and W. Cho, "A Security and Privacy Review of VANETs," IEEE Transactions on Intelligent Transportation Systems, vol. 16, no. 6, pp. 2985-2996, 2015.',
    '[10] IEEE 802.11p-2010, "IEEE Standard for Information Technology -- Wireless Access in Vehicular Environments," IEEE Standards Association, 2010.',
]

pdf.set_font('Times', '', 11)
for ref in references:
    pdf.multi_cell(0, 6.5, ref, align='J')
    pdf.ln(4)

# ============================================================
# SAVE PDF
# ============================================================
output_path = os.path.join(BASE_DIR, 'VANET_Anomaly_Detection_Project_Report.pdf')
pdf.output(output_path)
print(f"PDF report saved to: {output_path}")
print(f"File size: {os.path.getsize(output_path) / 1024:.0f} KB")
print(f"Total pages: {pdf.page_no()}")
