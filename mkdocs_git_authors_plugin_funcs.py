"""مولّد تلقائياً — مكتبة mkdocs_git_authors_plugin لـ APL.

مكتبة mkdocs_git_authors_plugin للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية mkdocs_git_authors_plugin، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

MKDOCS_GIT_AUTHORS_PLUGIN_FUNCS = {
    "مكدوكس_جيت_اوثورس_بلوجين_إعداد_جيت_اوثورس_بلوجين_إعداد": "mkdocs_git_authors_plugin.config.GitAuthorsPluginConfig",
    "مكدوكس_جيت_اوثورس_بلوجين_اجريجات_باج_إحصاءات": "mkdocs_git_authors_plugin.aggregate.page_stats",
    "مكدوكس_جيت_اوثورس_بلوجين_اجريجات_رانك_اوثورس": "mkdocs_git_authors_plugin.aggregate.rank_authors",
    "مكدوكس_جيت_اوثورس_بلوجين_اجريجات_سيت_إحصاءات": "mkdocs_git_authors_plugin.aggregate.site_stats",
    "مكدوكس_جيت_اوثورس_بلوجين_اجريجات_كونتريبوتيون": "mkdocs_git_authors_plugin.aggregate.contribution",
    "مكدوكس_جيت_اوثورس_بلوجين_اوثورس_ملف_حمّل_اوثورس_ملف": "mkdocs_git_authors_plugin.authors_file.load_authors_file",
    "مكدوكس_جيت_اوثورس_بلوجين_باثس_جيت_مسار": "mkdocs_git_authors_plugin.paths.git_path",
    "مكدوكس_جيت_اوثورس_بلوجين_باثس_ديريكتوريس_وب_إلى": "mkdocs_git_authors_plugin.paths.directories_up_to",
    "مكدوكس_جيت_اوثورس_بلوجين_باثس_نيستيد_ريبوسيتوري": "mkdocs_git_authors_plugin.paths.nested_repository",
    "مكدوكس_جيت_اوثورس_بلوجين_باثس_هل_يكسكلوديد": "mkdocs_git_authors_plugin.paths.is_excluded",
    "مكدوكس_جيت_اوثورس_بلوجين_باثس_هل_ينسيد": "mkdocs_git_authors_plugin.paths.is_inside",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_بويلد_حالة": "mkdocs_git_authors_plugin.plugin.BuildState",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_إعداد": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_config",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_باج_كونتيكست": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_page_context",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_باج_كونتينت": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_page_content",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_باج_ماركدون": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_page_markdown",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_ستارتوب": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_startup",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_سيرف": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_serve",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_جيت_اوثورس_بلوجين_عند_ناف": "mkdocs_git_authors_plugin.plugin.GitAuthorsPlugin.on_nav",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_ريبو": "mkdocs_git_authors_plugin.plugin.Repo",
    "مكدوكس_جيت_اوثورس_بلوجين_بلوجين_فالباك": "mkdocs_git_authors_plugin.plugin.Fallback",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_بورسيلين_بارس_بلام": "mkdocs_git_authors_plugin.git.porcelain.parse_blame",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_بورسيلين_بارس_كو_اوثورس": "mkdocs_git_authors_plugin.git.porcelain.parse_co_authors",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_بورسيلين_بلام_سطر": "mkdocs_git_authors_plugin.git.porcelain.BlameLine",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_بورسيلين_سينثيتيك_بلام": "mkdocs_git_authors_plugin.git.porcelain.synthetic_blame",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_بورسيلين_هل_ونكوميتيد": "mkdocs_git_authors_plugin.git.porcelain.is_uncommitted",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_بلام": "mkdocs_git_authors_plugin.git.runner.blame",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_جيت_خطأ": "mkdocs_git_authors_plugin.git.runner.GitError",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_ريبلاك_ريفس": "mkdocs_git_authors_plugin.git.runner.replace_refs",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_ريبو_حالة": "mkdocs_git_authors_plugin.git.runner.RepoState",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_ريبو_حالة_2": "mkdocs_git_authors_plugin.git.runner.repo_state",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_ريبو_روت": "mkdocs_git_authors_plugin.git.runner.repo_root",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_شغّل_جيت": "mkdocs_git_authors_plugin.git.runner.run_git",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_كوميت_عدد": "mkdocs_git_authors_plugin.git.runner.commit_count",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_كوميت_ميساجيس": "mkdocs_git_authors_plugin.git.runner.commit_messages",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_هل_شالو": "mkdocs_git_authors_plugin.git.runner.is_shallow",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_هل_ونتراكيد_جديد": "mkdocs_git_authors_plugin.git.runner.is_untracked_new",
    "مكدوكس_جيت_اوثورس_بلوجين_ذاكرة_مؤقتة_اتريبوتيس_فيليس": "mkdocs_git_authors_plugin.cache.attributes_files",
    "مكدوكس_جيت_اوثورس_بلوجين_ذاكرة_مؤقتة_اسيجنس_صفّي": "mkdocs_git_authors_plugin.cache.assigns_filter",
    "مكدوكس_جيت_اوثورس_بلوجين_ذاكرة_مؤقتة_ملف_مفتاح": "mkdocs_git_authors_plugin.cache.file_key",
    "مكدوكس_جيت_اوثورس_بلوجين_ريندير_اوثور_ورل": "mkdocs_git_authors_plugin.render.author_url",
    "مكدوكس_جيت_اوثورس_بلوجين_ريندير_اوثورس_إلى_ديكتس": "mkdocs_git_authors_plugin.render.authors_to_dicts",
    "مكدوكس_جيت_اوثورس_بلوجين_ريندير_باج_اوثورس_هتمل": "mkdocs_git_authors_plugin.render.page_authors_html",
    "مكدوكس_جيت_اوثورس_بلوجين_ريندير_بيرسينت": "mkdocs_git_authors_plugin.render.percent",
    "مكدوكس_جيت_اوثورس_بلوجين_ريندير_ريبلاك_تاجس": "mkdocs_git_authors_plugin.render.replace_tags",
    "مكدوكس_جيت_اوثورس_بلوجين_ريندير_سيت_اوثورس_هتمل": "mkdocs_git_authors_plugin.render.site_authors_html",
    "مكدوكس_جيت_اوثورس_بلوجين_ريندير_فورمات_تاريخ_ووقت": "mkdocs_git_authors_plugin.render.format_datetime",
    "مكدوكس_جيت_اوثورس_بلوجين_سي_ريس_سي_وارنينجس": "mkdocs_git_authors_plugin.ci.raise_ci_warnings",
    "مكدوكس_جيت_اوثورس_بلوجين_موديل_اوثور": "mkdocs_git_authors_plugin.model.Author",
    "مكدوكس_جيت_اوثورس_بلوجين_موديل_باج_إحصاءات": "mkdocs_git_authors_plugin.model.PageStats",
    "مكدوكس_جيت_اوثورس_بلوجين_موديل_سيت_إحصاءات": "mkdocs_git_authors_plugin.model.SiteStats",
}

MKDOCS_GIT_AUTHORS_PLUGIN_CONSTS = {
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_بورسيلين_ونكوميتيد_SHA": "mkdocs_git_authors_plugin.git.porcelain.UNCOMMITTED_SHA",
    "مكدوكس_جيت_اوثورس_بلوجين_جيت_رونير_كوميتس_PER_CALL": "mkdocs_git_authors_plugin.git.runner.COMMITS_PER_CALL",
}

IMPORT_MODULES = ['mkdocs_git_authors_plugin', 'mkdocs_git_authors_plugin.aggregate', 'mkdocs_git_authors_plugin.authors_file', 'mkdocs_git_authors_plugin.cache', 'mkdocs_git_authors_plugin.ci', 'mkdocs_git_authors_plugin.config', 'mkdocs_git_authors_plugin.git.porcelain', 'mkdocs_git_authors_plugin.git.runner', 'mkdocs_git_authors_plugin.model', 'mkdocs_git_authors_plugin.paths', 'mkdocs_git_authors_plugin.plugin', 'mkdocs_git_authors_plugin.render']
IMPORT_CHECK = r"(?<![\w.])(?:mkdocs_git_authors_plugin)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

MKDOCS_GIT_AUTHORS_PLUGIN_HELP = [
    "# mkdocs_git_authors_plugin - مكتبة mkdocs_git_authors_plugin للغة APL",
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
