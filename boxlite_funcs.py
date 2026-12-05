"""مولّد تلقائياً — مكتبة boxlite لـ APL.

مكتبة boxlite للغة APL.

كل الأسماء وُلّدت آلياً من معرّفات الحزمة الحقيقية boxlite، وتُرجم كل اسم إلى مسار
Python كامل. كل عنصر يشير إلى كائن Python حقيقي في الحزمة.
"""

import re

BOXLITE_FUNCS = {
    "بوكسليت_اجينتس_اجينت": "boxlite.agents.Agent",
    "بوكسليت_اجينتس_اجينت_أغلق": "boxlite.agents.Agent.close",
    "بوكسليت_اجينتس_اجينت_إعداد": "boxlite.agents.AgentConfig",
    "بوكسليت_اجينتس_اجينت_إنشاء_خيارات": "boxlite.agents.AgentCreateOptions",
    "بوكسليت_اجينتس_اجينت_انتظار_خيارات": "boxlite.agents.AgentWaitOptions",
    "بوكسليت_اجينتس_اجينت_انسوير": "boxlite.agents.AgentAnswer",
    "بوكسليت_اجينتس_اجينت_بيرميسيون": "boxlite.agents.AgentPermission",
    "بوكسليت_اجينتس_اجينت_بيرميسيون_ريسبونس": "boxlite.agents.AgentPermissionResponse",
    "بوكسليت_اجينتس_اجينت_تورن": "boxlite.agents.AgentTurn",
    "بوكسليت_اجينتس_اجينت_تورن_انتظار": "boxlite.agents.AgentTurn.wait",
    "بوكسليت_اجينتس_اجينت_تورن_حالة": "boxlite.agents.AgentTurnState",
    "بوكسليت_اجينتس_اجينت_تورن_ستير": "boxlite.agents.AgentTurn.steer",
    "بوكسليت_اجينتس_اجينت_تورن_يفينتس": "boxlite.agents.AgentTurn.events",
    "بوكسليت_اجينتس_اجينت_تورن_ينتيروبت": "boxlite.agents.AgentTurn.interrupt",
    "بوكسليت_اجينتس_اجينت_جلب_تورن": "boxlite.agents.Agent.get_turn",
    "بوكسليت_اجينتس_اجينت_حالة": "boxlite.agents.AgentState",
    "بوكسليت_اجينتس_اجينت_ريسبوند": "boxlite.agents.Agent.respond",
    "بوكسليت_اجينتس_اجينت_ريكويست": "boxlite.agents.AgentRequest",
    "بوكسليت_اجينتس_اجينت_ريكويستس": "boxlite.agents.Agent.requests",
    "بوكسليت_اجينتس_اجينت_ستيرينج_ريسيبت": "boxlite.agents.AgentSteeringReceipt",
    "بوكسليت_اجينتس_اجينت_سيند": "boxlite.agents.Agent.send",
    "بوكسليت_اجينتس_اجينت_سيند_خيارات": "boxlite.agents.AgentSendOptions",
    "بوكسليت_اجينتس_اجينت_كابابيليتيس": "boxlite.agents.AgentCapabilities",
    "بوكسليت_اجينتس_اجينت_كونترول_خيارات": "boxlite.agents.AgentControlOptions",
    "بوكسليت_اجينتس_اجينت_كويستيون": "boxlite.agents.AgentQuestion",
    "بوكسليت_اجينتس_اجينت_نتيجة": "boxlite.agents.AgentResult",
    "بوكسليت_اجينتس_اجينت_يفينت": "boxlite.agents.AgentEvent",
    "بوكسليت_اجينتس_اجينت_يفينت_تدفق": "boxlite.agents.AgentEventStream",
    "بوكسليت_اجينتس_اجينت_يفينت_تدفق_اكلوس": "boxlite.agents.AgentEventStream.aclose",
    "بوكسليت_اجينتس_اجينت_يفينت_تدفق_وبينيد": "boxlite.agents.AgentEventStream.opened",
    "بوكسليت_اجينتس_اجينت_يفينتس": "boxlite.agents.Agent.events",
    "بوكسليت_اجينتس_اجينت_يفينتس_خيارات": "boxlite.agents.AgentEventsOptions",
    "بوكسليت_اجينتس_اجينتس": "boxlite.agents.Agents",
    "بوكسليت_اجينتس_اجينتس_إنشاء": "boxlite.agents.Agents.create",
    "بوكسليت_اجينتس_اجينتس_جلب": "boxlite.agents.Agents.get",
    "بوكسليت_بروسيربوكس_بروسير_بوكس": "boxlite.browserbox.BrowserBox",
    "بوكسليت_بروسيربوكس_بروسير_بوكس_بليوريغت_يندبوينت": "boxlite.browserbox.BrowserBox.playwright_endpoint",
    "بوكسليت_بروسيربوكس_بروسير_بوكس_خيارات": "boxlite.browserbox.BrowserBoxOptions",
    "بوكسليت_بروسيربوكس_بروسير_بوكس_كونيكت": "boxlite.browserbox.BrowserBox.connect",
    "بوكسليت_بروسيربوكس_بروسير_بوكس_يندبوينت": "boxlite.browserbox.BrowserBox.endpoint",
    "بوكسليت_سكيلبوكس_سكيل_بوكس": "boxlite.skillbox.SkillBox",
    "بوكسليت_سكيلبوكس_سكيل_بوكس_استدعاء": "boxlite.skillbox.SkillBox.call",
    "بوكسليت_سكيلبوكس_سكيل_بوكس_انتظار_ونتيل_ريدي": "boxlite.skillbox.SkillBox.wait_until_ready",
    "بوكسليت_سكيلبوكس_سكيل_بوكس_ينستال_سكيل": "boxlite.skillbox.SkillBox.install_skill",
    "بوكسليت_سيمبليبوكس_بوكس_تونيل": "boxlite.simplebox.BoxTunnel",
    "بوكسليت_سيمبليبوكس_بوكس_تونيل_توكين": "boxlite.simplebox.BoxTunnel.token",
    "بوكسليت_سيمبليبوكس_بوكس_تونيل_فوروارد": "boxlite.simplebox.BoxTunnel.forward",
    "بوكسليت_سيمبليبوكس_بوكس_تونيل_كونيكت": "boxlite.simplebox.BoxTunnel.connect",
    "بوكسليت_سيمبليبوكس_بوكس_تونيل_هل_بوبليك": "boxlite.simplebox.BoxTunnel.is_public",
    "بوكسليت_سيمبليبوكس_بوكس_تونيل_وري": "boxlite.simplebox.BoxTunnel.uri",
    "بوكسليت_سيمبليبوكس_تدفق_نوع": "boxlite.simplebox.StreamType",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس": "boxlite.simplebox.SimpleBox",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_إيقاف": "boxlite.simplebox.SimpleBox.stop",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_انسخ_اوت": "boxlite.simplebox.SimpleBox.copy_out",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_انسخ_ين": "boxlite.simplebox.SimpleBox.copy_in",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_بدء": "boxlite.simplebox.SimpleBox.start",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_تونيل": "boxlite.simplebox.SimpleBox.tunnel",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_شوتدون": "boxlite.simplebox.SimpleBox.shutdown",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_معلومات": "boxlite.simplebox.SimpleBox.info",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_ميتريكس": "boxlite.simplebox.SimpleBox.metrics",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_يكسيك": "boxlite.simplebox.SimpleBox.exec",
    "بوكسليت_سيمبليبوكس_سيمبل_بوكس_يكسيكوتيونس": "boxlite.simplebox.SimpleBox.executions",
    "بوكسليت_سيمبليبوكس_نيتورك_هاندل": "boxlite.simplebox.NetworkHandle",
    "بوكسليت_سيمبليبوكس_نيتورك_هاندل_تونيل": "boxlite.simplebox.NetworkHandle.tunnel",
    "بوكسليت_سيمبليبوكس_نيتورك_هاندل_حدّث_اوتباوند": "boxlite.simplebox.NetworkHandle.update_outbound",
    "بوكسليت_سيمبليبوكس_نيتورك_هاندل_حدّث_ينباوند": "boxlite.simplebox.NetworkHandle.update_inbound",
    "بوكسليت_سيمبليبوكس_نيتورك_هاندل_ريفوك_تونيل": "boxlite.simplebox.NetworkHandle.revoke_tunnel",
    "بوكسليت_سيمبليبوكس_يكسيكوتيونس": "boxlite.simplebox.Executions",
    "بوكسليت_سيمبليبوكس_يكسيكوتيونس_اتاتش": "boxlite.simplebox.Executions.attach",
    "بوكسليت_سيمبليبوكس_يكسيكوتيونس_جلب": "boxlite.simplebox.Executions.get",
    "بوكسليت_سيمبليبوكس_يكسيكوتيونس_قائمة": "boxlite.simplebox.Executions.list",
    "بوكسليت_كريدينتيال_كريدينتيال": "boxlite.credential.Credential",
    "بوكسليت_كريدينتيال_كريدينتيال_جلب_توكين": "boxlite.credential.Credential.get_token",
    "بوكسليت_كوديبوكس_كود_بوكس": "boxlite.codebox.CodeBox",
    "بوكسليت_كوديبوكس_كود_بوكس_شغّل": "boxlite.codebox.CodeBox.run",
    "بوكسليت_كوديبوكس_كود_بوكس_شغّل_سكريبت": "boxlite.codebox.CodeBox.run_script",
    "بوكسليت_كوديبوكس_كود_بوكس_ينستال_باكاج": "boxlite.codebox.CodeBox.install_package",
    "بوكسليت_كوديبوكس_كود_بوكس_ينستال_باكاجيس": "boxlite.codebox.CodeBox.install_packages",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس": "boxlite.computerbox.ComputerBox",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_انتظار_ونتيل_ريدي": "boxlite.computerbox.ComputerBox.wait_until_ready",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_تريبل_كليك": "boxlite.computerbox.ComputerBox.triple_click",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_جلب_سكرين_حجم": "boxlite.computerbox.ComputerBox.get_screen_size",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_داوبل_كليك": "boxlite.computerbox.ComputerBox.double_click",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_سكرول": "boxlite.computerbox.ComputerBox.scroll",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_سكرينشوت": "boxlite.computerbox.ComputerBox.screenshot",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_كورسور_بوسيتيون": "boxlite.computerbox.ComputerBox.cursor_position",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_ماوس_موف": "boxlite.computerbox.ComputerBox.mouse_move",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_مفتاح": "boxlite.computerbox.ComputerBox.key",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_ميدل_كليك": "boxlite.computerbox.ComputerBox.middle_click",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_نوع": "boxlite.computerbox.ComputerBox.type",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_يسار_كليك": "boxlite.computerbox.ComputerBox.left_click",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_يسار_كليك_دراج": "boxlite.computerbox.ComputerBox.left_click_drag",
    "بوكسليت_كومبوتيربوكس_كومبوتير_بوكس_يمين_كليك": "boxlite.computerbox.ComputerBox.right_click",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_بوكس_رونتيم": "boxlite.orchestration.box_runtime.BoxRuntime",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_بوكس_رونتيم_إنشاء_بوكس": "boxlite.orchestration.box_runtime.BoxRuntime.create_box",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_بوكس_رونتيم_إيقاف_كل": "boxlite.orchestration.box_runtime.BoxRuntime.stop_all",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_بوكس_رونتيم_انتظار_كل": "boxlite.orchestration.box_runtime.BoxRuntime.wait_all",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_بوكس_رونتيم_شوتدون": "boxlite.orchestration.box_runtime.BoxRuntime.shutdown",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_بوكس_رونتيم_قائمة_بوكسيس": "boxlite.orchestration.box_runtime.BoxRuntime.list_boxes",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس": "boxlite.orchestration.box_runtime.ManagedBox",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس_إيقاف": "boxlite.orchestration.box_runtime.ManagedBox.stop",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس_انتظار": "boxlite.orchestration.box_runtime.ManagedBox.wait",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس_بدء": "boxlite.orchestration.box_runtime.ManagedBox.start",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس_تاسك": "boxlite.orchestration.box_runtime.ManagedBox.task",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس_شغّل": "boxlite.orchestration.box_runtime.ManagedBox.run",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس_عند_ميساج": "boxlite.orchestration.box_runtime.ManagedBox.on_message",
    "بوكسليت_ورتشيستراتيون_بوكس_رونتيم_ماناجيد_بوكس_عند_يفينت": "boxlite.orchestration.box_runtime.ManagedBox.on_event",
    "بوكسليت_ورتشيستراتيون_جويست_بوكسليت_رونتيم_إيقاف": "boxlite.orchestration.guest.boxlite_runtime.stop",
    "بوكسليت_ورتشيستراتيون_جويست_بوكسليت_رونتيم_بوبليش_يفينت": "boxlite.orchestration.guest.boxlite_runtime.publish_event",
    "بوكسليت_ورتشيستراتيون_جويست_بوكسليت_رونتيم_سيند_ميساج": "boxlite.orchestration.guest.boxlite_runtime.send_message",
    "بوكسليت_ورتشيستراتيون_جويست_بوكسليت_رونتيم_شغّل_فوريفير": "boxlite.orchestration.guest.boxlite_runtime.run_forever",
    "بوكسليت_ورتشيستراتيون_جويست_بوكسليت_رونتيم_عند_ميساج": "boxlite.orchestration.guest.boxlite_runtime.on_message",
    "بوكسليت_ورتشيستراتيون_جويست_بوكسليت_رونتيم_عند_يفينت": "boxlite.orchestration.guest.boxlite_runtime.on_event",
    "بوكسليت_يرورس_إعداد_خطأ": "boxlite.errors.ConfigError",
    "بوكسليت_يرورس_الريدي_يكسيستس_خطأ": "boxlite.errors.AlreadyExistsError",
    "بوكسليت_يرورس_بارس_خطأ": "boxlite.errors.ParseError",
    "بوكسليت_يرورس_بوكسليت_خطأ": "boxlite.errors.BoxliteError",
    "بوكسليت_يرورس_داتاباس_خطأ": "boxlite.errors.DatabaseError",
    "بوكسليت_يرورس_ريساورك_يكسهاوستيد_خطأ": "boxlite.errors.ResourceExhaustedError",
    "بوكسليت_يرورس_ستوبيد_خطأ": "boxlite.errors.StoppedError",
    "بوكسليت_يرورس_ستوراج_خطأ": "boxlite.errors.StorageError",
    "بوكسليت_يرورس_سيسيون_ريبيد_خطأ": "boxlite.errors.SessionReapedError",
    "بوكسليت_يرورس_مهلة_خطأ": "boxlite.errors.TimeoutError",
    "بوكسليت_يرورس_ميتاداتا_خطأ": "boxlite.errors.MetadataError",
    "بوكسليت_يرورس_نوت_فاوند_خطأ": "boxlite.errors.NotFoundError",
    "بوكسليت_يرورس_نيتورك_خطأ": "boxlite.errors.NetworkError",
    "بوكسليت_يرورس_وبستريم_ونافيلابل_خطأ": "boxlite.errors.UpstreamUnavailableError",
    "بوكسليت_يرورس_ونسوبورتيد_خطأ": "boxlite.errors.UnsupportedError",
    "بوكسليت_يرورس_يكسيك_خطأ": "boxlite.errors.ExecError",
    "بوكسليت_يرورس_يكسيكوتيون_خطأ": "boxlite.errors.ExecutionError",
    "بوكسليت_يرورس_يماج_خطأ": "boxlite.errors.ImageError",
    "بوكسليت_يرورس_ينتيرنال_خطأ": "boxlite.errors.InternalError",
    "بوكسليت_يرورس_ينجين_خطأ": "boxlite.errors.EngineError",
    "بوكسليت_يرورس_ينفاليد_ارجومينت_خطأ": "boxlite.errors.InvalidArgumentError",
    "بوكسليت_يرورس_ينفاليد_حالة_خطأ": "boxlite.errors.InvalidStateError",
    "بوكسليت_يكسيك_يكسيك_نتيجة": "boxlite.exec.ExecResult",
    "بوكسليت_ينتيراكتيفيبوكس_ينتيراكتيف_بوكس": "boxlite.interactivebox.InteractiveBox",
    "بوكسليت_ينتيراكتيفيبوكس_ينتيراكتيف_بوكس_انتظار": "boxlite.interactivebox.InteractiveBox.wait",
}

BOXLITE_CONSTS = {
    "بوكسليت_بروسيربوكس_TYPE_تشيكينج": "boxlite.browserbox.TYPE_CHECKING",
    "بوكسليت_سكيلبوكس_TYPE_تشيكينج": "boxlite.skillbox.TYPE_CHECKING",
    "بوكسليت_سيمبليبوكس_TYPE_تشيكينج": "boxlite.simplebox.TYPE_CHECKING",
    "بوكسليت_سيمبليبوكس_تدفق_نوع_ستداوت": "boxlite.simplebox.StreamType.STDOUT",
    "بوكسليت_سيمبليبوكس_تدفق_نوع_ستدير": "boxlite.simplebox.StreamType.STDERR",
    "بوكسليت_كوديبوكس_TYPE_تشيكينج": "boxlite.codebox.TYPE_CHECKING",
    "بوكسليت_كومبوتيربوكس_TYPE_تشيكينج": "boxlite.computerbox.TYPE_CHECKING",
    "بوكسليت_كونستانتس_GUEST_IP": "boxlite.constants.GUEST_IP",
    "بوكسليت_كونستانتس_افتراضي_CPUS": "boxlite.constants.DEFAULT_CPUS",
    "بوكسليت_كونستانتس_افتراضي_ميموري_MIB": "boxlite.constants.DEFAULT_MEMORY_MIB",
    "بوكسليت_كونستانتس_بروسيربوكس_PORT": "boxlite.constants.BROWSERBOX_PORT",
    "بوكسليت_كونستانتس_ديسكتوب_READY_RETRY_DELAY": "boxlite.constants.DESKTOP_READY_RETRY_DELAY",
    "بوكسليت_كونستانتس_ديسكتوب_READY_مهلة": "boxlite.constants.DESKTOP_READY_TIMEOUT",
    "بوكسليت_كونستانتس_سكيلبوكس_DISK_SIZE_GB": "boxlite.constants.SKILLBOX_DISK_SIZE_GB",
    "بوكسليت_كونستانتس_سكيلبوكس_GUI_HTTPS_PORT": "boxlite.constants.SKILLBOX_GUI_HTTPS_PORT",
    "بوكسليت_كونستانتس_سكيلبوكس_GUI_HTTP_PORT": "boxlite.constants.SKILLBOX_GUI_HTTP_PORT",
    "بوكسليت_كونستانتس_سكيلبوكس_IMAGE": "boxlite.constants.SKILLBOX_IMAGE",
    "بوكسليت_كونستانتس_سكيلبوكس_ميموري_MIB": "boxlite.constants.SKILLBOX_MEMORY_MIB",
    "بوكسليت_كونستانتس_كومبوتيربوكس_CPUS": "boxlite.constants.COMPUTERBOX_CPUS",
    "بوكسليت_كونستانتس_كومبوتيربوكس_GUI_HTTPS_PORT": "boxlite.constants.COMPUTERBOX_GUI_HTTPS_PORT",
    "بوكسليت_كونستانتس_كومبوتيربوكس_GUI_HTTP_PORT": "boxlite.constants.COMPUTERBOX_GUI_HTTP_PORT",
    "بوكسليت_كونستانتس_كومبوتيربوكس_IMAGE": "boxlite.constants.COMPUTERBOX_IMAGE",
    "بوكسليت_كونستانتس_كومبوتيربوكس_ديسبلي_WIDTH": "boxlite.constants.COMPUTERBOX_DISPLAY_WIDTH",
    "بوكسليت_كونستانتس_كومبوتيربوكس_ديسبلي_رقم": "boxlite.constants.COMPUTERBOX_DISPLAY_NUMBER",
    "بوكسليت_كونستانتس_كومبوتيربوكس_ديسبلي_هيغت": "boxlite.constants.COMPUTERBOX_DISPLAY_HEIGHT",
    "بوكسليت_كونستانتس_كومبوتيربوكس_ميموري_MIB": "boxlite.constants.COMPUTERBOX_MEMORY_MIB",
    "بوكسليت_ورتشيستراتيون_جويست_بوكسليت_رونتيم_BOX_NAME": "boxlite.orchestration.guest.boxlite_runtime.BOX_NAME",
    "بوكسليت_يكسيك_TYPE_تشيكينج": "boxlite.exec.TYPE_CHECKING",
    "بوكسليت_ينتيراكتيفيبوكس_TYPE_تشيكينج": "boxlite.interactivebox.TYPE_CHECKING",
}

IMPORT_MODULES = ['boxlite', 'boxlite.agents', 'boxlite.browserbox', 'boxlite.codebox', 'boxlite.computerbox', 'boxlite.constants', 'boxlite.credential', 'boxlite.errors', 'boxlite.exec', 'boxlite.interactivebox', 'boxlite.orchestration.box_runtime', 'boxlite.orchestration.guest.boxlite_runtime', 'boxlite.simplebox', 'boxlite.skillbox']
IMPORT_CHECK = r"(?<![\w.])(?:boxlite)\."
IMPORT_STATEMENT = "import " + ", ".join(IMPORT_MODULES)

BOXLITE_HELP = [
    "# boxlite - مكتبة boxlite للغة APL",
]

_BOXLITE_TOKEN = re.compile(
    r"(?P<dot>\.)?"
    r"(?P<word>(?!\d)[\w\u064B-\u065F\u0670]+)"
    r"(?P<open>\s*\()?"
)

USER_NAMES = set()


def _boxlite_replace(match):
    dot = match.group("dot")
    word = match.group("word")
    open_paren = match.group("open")
    if word in USER_NAMES:
        return match.group(0)
    if dot:
        return match.group(0)
    if word in BOXLITE_CONSTS:
        return BOXLITE_CONSTS[word]
    if word in BOXLITE_FUNCS:
        return BOXLITE_FUNCS[word] + (open_paren or "")
    return match.group(0)


def BOXLITE_SUBSTITUTE(text):
    """يترجم كلمات المكتبة في نص واحد ويُرجع المترجم."""
    if not text:
        return text
    return _BOXLITE_TOKEN.sub(_boxlite_replace, text)
