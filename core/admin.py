from django.contrib import admin
from .models import Profile, Item, Contact

admin.site.site_header = 'João Dev | Administração'
admin.site.register(Profile)


@admin.register(Item)
class ItemAdmin(admin.ModelAdmin):
    list_display = ('title', 'kind', 'order', 'visible')
    list_filter = ('kind', 'visible')
    search_fields = ('title', 'description')


@admin.register(Contact)
class ContactAdmin(admin.ModelAdmin):
    list_display = ('name', 'email', 'created', 'read')
    readonly_fields = ('name', 'email', 'message', 'created')

    def has_add_permission(self, request):
        return False
