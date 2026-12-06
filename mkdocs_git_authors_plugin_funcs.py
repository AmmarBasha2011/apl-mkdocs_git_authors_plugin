"""مولّد تلقائياً — مكتبة mkdocs_git_authors_plugin لـ APL.

مكتبة mkdocs_git_authors_plugin — مكتبة mkdocs_git_authors_plugin للغة APL للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_git_authors_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_GIT_AUTHORS_PLUGIN_FUNCS = {
    "مكدوكس_جيت_اوثورس_بلوجين_إعداد_جيت_اوثورس_بلوجين_إعداد": "mkdocs_git_authors_plugin.config.GitAuthorsPluginConfig",
    "مكدوكس_استثناء_استثناء": "mkdocs_git_authors_plugin.exclude.exclude",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin",
    "مكدوكس_بلوجين_جيت_اوثورس_بلوجين_ريبو": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.repo",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_إعداد": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_config",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_باج_كونتيكست": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_page_context",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_باج_كونتينت": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_page_content",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_ستارتوب": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_startup",
    "مكدوكس_بلوجين_جيت_اوثورس_بلوجين_عند_فيليس": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_files",
    "مكدوكس_جيت_اوثور_اوثور": "mkdocs_git_authors_plugin.git.author.Author",
    "مكدوكس_جيت_اوثور_اوثور_أسطر": "mkdocs_git_authors_plugin.git.author.Author.lines",
    "مكدوكس_جيت_اوثور_اوثور_أضف_أسطر": "mkdocs_git_authors_plugin.git.author.Author.add_lines",
    "مكدوكس_جيت_اوثور_اوثور_اسم": "mkdocs_git_authors_plugin.git.author.Author.name",
    "مكدوكس_جيت_اوثور_اوثور_باج": "mkdocs_git_authors_plugin.git.author.Author.page",
    "مكدوكس_جيت_اوثور_اوثور_تاريخ_ووقت": "mkdocs_git_authors_plugin.git.author.Author.datetime",
    "مكدوكس_جيت_اوثور_اوثور_كونتريبوتيون": "mkdocs_git_authors_plugin.git.author.Author.contribution",
    "مكدوكس_جيت_اوثور_اوثور_يميل": "mkdocs_git_authors_plugin.git.author.Author.email",
    "مكدوكس_جيت_باج_باج": "mkdocs_git_authors_plugin.git.page.Page",
    "مكدوكس_جيت_باج_باج_أضف_إجمالي_أسطر": "mkdocs_git_authors_plugin.git.page.Page.add_total_lines",
    "مكدوكس_جيت_باج_باج_إجمالي_أسطر": "mkdocs_git_authors_plugin.git.page.Page.total_lines",
    "مكدوكس_جيت_باج_باج_جلب_اوثورس": "mkdocs_git_authors_plugin.git.page.Page.get_authors",
    "مكدوكس_جيت_باج_باج_مسار": "mkdocs_git_authors_plugin.git.page.Page.path",
    "مكدوكس_جيت_ريبو_ريبو": "mkdocs_git_authors_plugin.git.repo.Repo",
    "مكدوكس_جيت_ريبو_ريبو_أضف_إجمالي_أسطر": "mkdocs_git_authors_plugin.git.repo.Repo.add_total_lines",
    "مكدوكس_جيت_ريبو_ريبو_إجمالي_أسطر": "mkdocs_git_authors_plugin.git.repo.Repo.total_lines",
    "مكدوكس_جيت_ريبو_ريبو_إعداد": "mkdocs_git_authors_plugin.git.repo.Repo.config",
    "مكدوكس_جيت_ريبو_ريبو_اوثور": "mkdocs_git_authors_plugin.git.repo.Repo.author",
    "مكدوكس_جيت_ريبو_ريبو_باج": "mkdocs_git_authors_plugin.git.repo.Repo.page",
    "مكدوكس_جيت_ريبو_ريبو_جد_ريبو_روت": "mkdocs_git_authors_plugin.git.repo.Repo.find_repo_root",
    "مكدوكس_جيت_ريبو_ريبو_جلب_اوثورس": "mkdocs_git_authors_plugin.git.repo.Repo.get_authors",
    "مكدوكس_جيت_ريبو_ريبو_جلب_كوميت": "mkdocs_git_authors_plugin.git.repo.Repo.get_commit",
    "مكدوكس_جيت_ريبو_ريبو_ضبط_إعداد": "mkdocs_git_authors_plugin.git.repo.Repo.set_config",
    "مكدوكس_جيت_ريبو_مجرد_ريبو_وبجيكت": "mkdocs_git_authors_plugin.git.repo.AbstractRepoObject",
    "مكدوكس_جيت_ريبو_مجرد_ريبو_وبجيكت_ريبو": "mkdocs_git_authors_plugin.git.repo.AbstractRepoObject.repo",
    "مكدوكس_جيت_كوماند_جيت_كوماند": "mkdocs_git_authors_plugin.git.command.GitCommand",
    "مكدوكس_جيت_كوماند_جيت_كوماند_خطأ": "mkdocs_git_authors_plugin.git.command.GitCommandError",
    "مكدوكس_جيت_كوماند_جيت_كوماند_ستداوت": "mkdocs_git_authors_plugin.git.command.GitCommand.stdout",
    "مكدوكس_جيت_كوماند_جيت_كوماند_ستدير": "mkdocs_git_authors_plugin.git.command.GitCommand.stderr",
    "مكدوكس_جيت_كوماند_جيت_كوماند_شغّل": "mkdocs_git_authors_plugin.git.command.GitCommand.run",
    "مكدوكس_جيت_كوماند_جيت_كوماند_ضبط_ارجس": "mkdocs_git_authors_plugin.git.command.GitCommand.set_args",
    "مكدوكس_جيت_كوماند_جيت_كوماند_ضبط_كوماند": "mkdocs_git_authors_plugin.git.command.GitCommand.set_command",
    "مكدوكس_جيت_كوميت_كوميت": "mkdocs_git_authors_plugin.git.commit.Commit",
    "مكدوكس_جيت_كوميت_كوميت_اوثور": "mkdocs_git_authors_plugin.git.commit.Commit.author",
    "مكدوكس_جيت_كوميت_كوميت_تاريخ_ووقت": "mkdocs_git_authors_plugin.git.commit.Commit.datetime",
    "مكدوكس_جيت_كوميت_كوميت_كو_اوثورس": "mkdocs_git_authors_plugin.git.commit.Commit.co_authors",
    "مكدوكس_جيت_اوثورس_بلوجين_سي_ريس_سي_وارنينجس": "mkdocs_git_authors_plugin.ci.raise_ci_warnings",
    "مكدوكس_سي_كوميت_عدد": "mkdocs_git_authors_plugin.ci.commit_count",
    "مكدوكس_سي_هل_شالو_كلون": "mkdocs_git_authors_plugin.ci.is_shallow_clone",
    "مكدوكس_سي_وركينج_ديريكتوري": "mkdocs_git_authors_plugin.ci.working_directory",
    "مكدوكس_وتيل_باج_اوثورس": "mkdocs_git_authors_plugin.util.page_authors",
    "مكدوكس_وتيل_باج_اوثورس_سوماري": "mkdocs_git_authors_plugin.util.page_authors_summary",
    "مكدوكس_وتيل_سيت_اوثورس_سوماري": "mkdocs_git_authors_plugin.util.site_authors_summary",
    "مكدوكس_وتيل_كوميت_تاريخ_ووقت": "mkdocs_git_authors_plugin.util.commit_datetime",
    "مكدوكس_وتيل_كوميت_تاريخ_ووقت_نص": "mkdocs_git_authors_plugin.util.commit_datetime_string",
    "مكدوكس_وتيل_وركينج_ديريكتوري": "mkdocs_git_authors_plugin.util.working_directory",
}

MKDOCS_GIT_AUTHORS_PLUGIN_CONSTS = {
}

IMPORT_MODULES = ['mkdocs_git_authors_plugin', 'mkdocs_git_authors_plugin.ci', 'mkdocs_git_authors_plugin.config', 'mkdocs_git_authors_plugin.exclude', 'mkdocs_git_authors_plugin.git.author', 'mkdocs_git_authors_plugin.git.command', 'mkdocs_git_authors_plugin.git.commit', 'mkdocs_git_authors_plugin.git.page', 'mkdocs_git_authors_plugin.git.repo', 'mkdocs_git_authors_plugin.plugin', 'mkdocs_git_authors_plugin.util']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_git_authors_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_GIT_AUTHORS_PLUGIN_HELP = [
    "# mkdocs_git_authors_plugin - مكتبة mkdocs_git_authors_plugin — مكتبة mkdocs_git_authors_plugin للغة APL للغة APL",
]

_MKDOCS_GIT_AUTHORS_PLUGIN_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _mkdocs_git_authors_plugin_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in MKDOCS_GIT_AUTHORS_PLUGIN_CONSTS:
        return MKDOCS_GIT_AUTHORS_PLUGIN_CONSTS[word]
    if word in MKDOCS_GIT_AUTHORS_PLUGIN_FUNCS:
        return MKDOCS_GIT_AUTHORS_PLUGIN_FUNCS[word] + (open_paren or "")
    return match.group(0)


def MKDOCS_GIT_AUTHORS_PLUGIN_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _MKDOCS_GIT_AUTHORS_PLUGIN_TOKEN.sub(_mkdocs_git_authors_plugin_replace, text)
