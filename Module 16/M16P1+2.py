import os
import tkinter as tk
from tkinter import messagebox, simpledialog


class GradeCalculatorApp:
    """Handles GUI input, grade calculation, formatted display, and file logging."""

    def __init__(self, root: tk.Tk, output_filename: str = "grade_results.txt") -> None:
        """Initialize the application with a hidden root window and output file path."""
        self.root = root
        self.root.withdraw()  # Hide main blank Tk window while using dialogs
        self.output_filename = output_filename

    def prompt_for_scores(self) -> tuple[str, list[float]] | None:
        """Prompt the user via GUI dialogs for a student name and numeric scores."""
        student_name = simpledialog.askstring(
            title="Grade Calculator - Input",
            prompt="Enter the student or record name:",
            parent=self.root,
        )
        if student_name is None:
            return None
        student_name = student_name.strip() or "Unnamed"

        raw_scores = simpledialog.askstring(
            title="Grade Calculator - Scores",
            prompt="Enter numeric scores separated by commas (e.g., 88.5, 92, 79):",
            parent=self.root,
        )
        if raw_scores is None:
            return None

        scores: list[float] = []
        for token in raw_scores.split(","):
            cleaned = token.strip()
            if not cleaned:
                continue
            try:
                scores.append(float(cleaned))
            except ValueError:
                messagebox.showerror(
                    title="Invalid Input",
                    message=f"'{cleaned}' is not a valid number.",
                    parent=self.root,
                )
                return None

        if not scores:
            messagebox.showerror(
                title="Missing Data",
                message="Please enter at least one valid score.",
                parent=self.root,
            )
            return None

        return student_name, scores

    @staticmethod
    def calculate_metrics(scores: list[float]) -> tuple[float, float, str]:
        """Compute total points, average score, and letter grade from a list of scores."""
        total_score = sum(scores)
        average_score = total_score / len(scores)

        if average_score >= 90:
            letter_grade = "A"
        elif average_score >= 80:
            letter_grade = "B"
        elif average_score >= 70:
            letter_grade = "C"
        elif average_score >= 60:
            letter_grade = "D"
        else:
            letter_grade = "F"

        return total_score, average_score, letter_grade

    @staticmethod
    def format_report(
        student_name: str,
        scores: list[float],
        total_score: float,
        average_score: float,
        letter_grade: str,
    ) -> str:
        """Build a clean, column-aligned report string with two decimal places."""
        lines = [
            "=" * 48,
            f"GRADE REPORT: {student_name}",
            "-" * 48,
            f"{'Item':<15}{'Score':>15}",
            "-" * 48,
        ]

        for index, score in enumerate(scores, start=1):
            lines.append(f"{f'Score #{index}':<15}{score:>15.2f}")

        lines.extend(
            [
                "-" * 48,
                f"{'Total':<15}{total_score:>15.2f}",
                f"{'Average':<15}{average_score:>15.2f}",
                f"{'Letter Grade':<15}{letter_grade:>15}",
                "=" * 48,
                "",
            ]
        )
        return "\n".join(lines)

    def save_report_to_file(self, report_text: str) -> None:
        """Append the formatted report to the output file, creating it if needed."""
        # Opening in append mode ('a') creates the file if missing and appends if present.
        with open(self.output_filename, mode="a", encoding="utf-8") as file_handle:
            file_handle.write(report_text + "\n")

    def display_results_window(self, report_text: str) -> None:
        """Show the formatted report in a dedicated graphical window."""
        result_win = tk.Toplevel(self.root)
        result_win.title("Calculated Results")
        result_win.geometry("460x320")

        text_widget = tk.Text(
            result_win,
            font=("Consolas", 10),
            wrap=tk.NONE,
            padx=12,
            pady=12,
        )
        text_widget.insert("1.0", report_text)
        text_widget.config(state=tk.DISABLED)
        text_widget.pack(fill=tk.BOTH, expand=True)

        close_button = tk.Button(result_win, text="Close", command=result_win.destroy)
        close_button.pack(pady=8)

        result_win.wait_window()

    def run(self) -> None:
        """Execute one full input -> calculation -> display -> save cycle."""
        collected = self.prompt_for_scores()
        if collected is None:
            return

        student_name, scores = collected
        total_score, average_score, letter_grade = self.calculate_metrics(scores)
        report_text = self.format_report(
            student_name=student_name,
            scores=scores,
            total_score=total_score,
            average_score=average_score,
            letter_grade=letter_grade,
        )

        print(report_text)
        self.save_report_to_file(report_text)
        self.display_results_window(report_text)


def main() -> None:
    """Start the Tkinter GUI application and run the grade calculation workflow."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    output_path = os.path.join(script_dir, "grade_results.txt")

    root = tk.Tk()
    app = GradeCalculatorApp(root=root, output_filename=output_path)
    app.run()
    root.destroy()


if __name__ == "__main__":
    main()
