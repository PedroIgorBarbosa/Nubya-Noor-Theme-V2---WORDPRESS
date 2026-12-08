# Dependency rules

functions.php loads inc/bootstrap.php. Bootstrap loads only completed, testable modules. setup and asset registration use Core APIs; rendering helpers may query Core using bounded queries. Integrations are presentation adapters and must not store subscribers or implement business/SEO databases.

Templates reference parts and registered patterns. Parts/patterns use native block markup; avoid runtime queries in PHP pattern registration. CSS depends on semantic aliases and presets; template CSS may refine but not redefine foundations. JS must be progressive enhancement; no duplicate native controls. Do not call external APIs or write to the database in theme bootstrap. Use escaping, i18n and explicit dependencies.
