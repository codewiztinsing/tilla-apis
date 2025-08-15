from django.contrib.auth.models import Permission
from django.contrib.contenttypes.models import ContentType
from accounts.models import User, Role, RoleChoices


class PermissionManager:
    """
    Permission manager for handling role-based permissions.
    """
    
    @staticmethod
    def get_admin_permissions():
        """
        Returns permissions for Admin role:
        - Can upload songs
        - Can create public playlists
        - Can view all play logs
        """
        permissions = []
        
        # Get content types for relevant models
        song_ct = ContentType.objects.get_for_model('music', 'Song') if ContentType.objects.filter(app_label='music', model='song').exists() else None
        playlist_ct = ContentType.objects.get_for_model('music', 'Playlist') if ContentType.objects.filter(app_label='music', model='playlist').exists() else None
        playlog_ct = ContentType.objects.get_for_model('music', 'PlayLog') if ContentType.objects.filter(app_label='music', model='playlog').exists() else None
        
        # Admin song permissions
        if song_ct:
            permissions.extend([
                'music.add_song',
                'music.change_song',
                'music.delete_song',
                'music.view_song',
            ])
        
        # Admin playlist permissions (including public playlists)
        if playlist_ct:
            permissions.extend([
                'music.add_playlist',
                'music.change_playlist',
                'music.delete_playlist',
                'music.view_playlist',
                'music.create_public_playlist',
            ])
        
        # Admin play log permissions (view all)
        if playlog_ct:
            permissions.extend([
                'music.view_playlog',
                'music.view_all_playlogs',
            ])
        
        return permissions
    
    @staticmethod
    def get_user_permissions():
        """
        Returns permissions for Regular User role:
        - Can create personal playlists
        - Can play songs
        - Can view their own play logs
        """
        permissions = []
        
        # Get content types for relevant models
        song_ct = ContentType.objects.get_for_model('music', 'Song') if ContentType.objects.filter(app_label='music', model='song').exists() else None
        playlist_ct = ContentType.objects.get_for_model('music', 'Playlist') if ContentType.objects.filter(app_label='music', model='playlist').exists() else None
        playlog_ct = ContentType.objects.get_for_model('music', 'PlayLog') if ContentType.objects.filter(app_label='music', model='playlog').exists() else None
        
        # User song permissions (view and play only)
        if song_ct:
            permissions.extend([
                'music.view_song',
                'music.play_song',
            ])
        
        # User playlist permissions (personal playlists only)
        if playlist_ct:
            permissions.extend([
                'music.add_playlist',
                'music.change_playlist',
                'music.delete_playlist',
                'music.view_playlist',
                'music.create_personal_playlist',
            ])
        
        # User play log permissions (own logs only)
        if playlog_ct:
            permissions.extend([
                'music.view_own_playlog',
            ])
        
        return permissions
    
    @staticmethod
    def assign_role_permissions(user, role_name):
        """
        Assign permissions to a user based on their role.
        """
        if role_name == RoleChoices.ADMIN:
            permissions = PermissionManager.get_admin_permissions()
        elif role_name == RoleChoices.USER:
            permissions = PermissionManager.get_user_permissions()
        else:
            return False
        
        # Clear existing permissions
        user.user_permissions.clear()
        
        # Assign new permissions
        for perm_codename in permissions:
            try:
                permission = Permission.objects.get(codename=perm_codename.split('.')[-1])
                user.user_permissions.add(permission)
            except Permission.DoesNotExist:
                continue
        
        return True
    
    @staticmethod
    def user_can_upload_songs(user):
        """Check if user can upload songs (Admin only)"""
        return user.role.name == RoleChoices.ADMIN
    
    @staticmethod
    def user_can_create_public_playlist(user):
        """Check if user can create public playlists (Admin only)"""
        return user.role.name == RoleChoices.ADMIN
    
    @staticmethod
    def user_can_view_all_playlogs(user):
        """Check if user can view all play logs (Admin only)"""
        return user.role.name == RoleChoices.ADMIN
    
    @staticmethod
    def user_can_create_personal_playlist(user):
        """Check if user can create personal playlists (Both roles)"""
        return user.role.name in [RoleChoices.ADMIN, RoleChoices.USER]
    
    @staticmethod
    def user_can_play_songs(user):
        """Check if user can play songs (Both roles)"""
        return user.role.name in [RoleChoices.ADMIN, RoleChoices.USER]
    
    @staticmethod
    def user_can_view_own_playlogs(user):
        """Check if user can view their own play logs (Both roles)"""
        return user.role.name in [RoleChoices.ADMIN, RoleChoices.USER]
