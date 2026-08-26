import curses

from .model import Output


def run_tui(
    output: Output,
    on_done,
    on_next,
) -> None:
    def screen(stdscr):
        curses.curs_set(0)
        curses.start_color()
        curses.use_default_colors()

        curses.init_pair(1, curses.COLOR_CYAN, -1)
        curses.init_pair(2, curses.COLOR_GREEN, -1)

        while True:
            stdscr.erase()

            height, width = stdscr.getmaxyx()

            title = "GYLIBER LABOR"

            stdscr.addstr(
                1,
                max(0, (width - len(title)) // 2),
                title,
                curses.color_pair(1) | curses.A_BOLD,
            )

            context = f"{output.context} — {output.assessment}"

            stdscr.addstr(
                4,
                4,
                context,
                curses.A_BOLD,
            )

            stdscr.addstr(
                6,
                4,
                output.question,
            )

            stdscr.addstr(
                8,
                4,
                output.instruction,
            )

            stdscr.addstr(
                height - 3,
                4,
                "[D] DONE    [N] NEXT    [Q] QUIT",
                curses.color_pair(2),
            )

            stdscr.refresh()

            key = stdscr.getch()

            if key in (ord("d"), ord("D")):
                on_done(output)
                return

            if key in (ord("n"), ord("N")):
                on_next(output)
                return

            if key in (ord("q"), ord("Q")):
                return

    curses.wrapper(screen)