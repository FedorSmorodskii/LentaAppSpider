import string
import random

LENTA_HOST = 'api.lenta.com'

MOBILE_USER_AGENT = 'okhttp/4.10.0'
APP_VERSION = '6.0.0'
CLIENT_OS = 'android_9_6.0.0'
MARKETING_PARTNER_KEY = 'mp404-fca14c4e9d5d613eceaaa4a4294285c3'
ADVERTISING_ID = '65d79af3-89be-4065-943d-404c202cb44f'
ADID = '8c625f2b0c11d15173ade60a154917da'
X_MOB_SGM = '3c659aa369bc0794'
BASE_DEVICE_ID = 'A-f91eb4ef-7800-4cba-a09e-{random_key}'

START_OFFSET = 0
ITEMS_PER_PAGE_MAX = 150

ITEMS_API_URL = 'https://api.lenta.com/v1/catalog/items'
ITEM_API_URL = 'https://api.lenta.com/v1/catalog/items/{rpc}'

PL_API_BODY = {
    "filters": {
        "multicheckbox": [],
        "checkbox": [],
        "range": [],
    },
    "sort": {
        "type": "popular",
        "order": "desc",
    },
    "limit": ITEMS_PER_PAGE_MAX,
    "offset": START_OFFSET,
}

SESSION_TOKEN = '2EDBF660632C773469035B4164BDA57A'
DEVICE_ID = 'A-8f99accf-9d83-4315-8835-6fb2d76f28c8'
QRATOR_TOKEN = 'c99bad02642d03bdee8f192bc5666521'
TIMESTAMP = '1772454684'
LOCAL_TIME = '2026-03-02T20:31:24.059+08:00'

DEFAULT_CITY = 'spb'

CITY_CONFIGS = {
    'spb': {
        'SESSION_TOKEN': SESSION_TOKEN,
        'DEVICE_ID': DEVICE_ID,
        'QRATOR_TOKEN': QRATOR_TOKEN,
        'TIMESTAMP': TIMESTAMP,
        'LOCAL_TIME': LOCAL_TIME,
    },
    'msk': {
        'SESSION_TOKEN': SESSION_TOKEN,
        'DEVICE_ID': DEVICE_ID,
        'QRATOR_TOKEN': '51417833aa3e7396b7c8b1e0ab78f072',
        'TIMESTAMP': '1772462813',
        'LOCAL_TIME': '2026-03-02T22:46:53.010+08:00',
    },
}

API_HEADERS_CATALOG = {
    'Accept-Encoding': 'gzip',
    'App-Version': '6.73.0',
    'Client': 'android_9_6.73.0_rustore',
    'Connection': 'Keep-Alive',
    'Content-Type': 'application/json; charset=utf-8',
    'DeviceId': DEVICE_ID,
    'Host': LENTA_HOST,
    'User-Agent': 'lo, 6.73.0',
    'X-Delivery-Mode': 'pickup',
    'X-Device-Brand': 'OnePlus',
    'X-Device-ID': DEVICE_ID,
    'X-Device-Name': 'OnePlus',
    'X-Device-OS': 'Android',
    'X-Device-OS-Version': '28',
    'X-Platform': 'omniapp',
    'X-Retail-Brand': 'lo',
    'SessionToken': SESSION_TOKEN,
    'Qrator-Token': QRATOR_TOKEN,
    'Timestamp': TIMESTAMP,
    'LocalTime': LOCAL_TIME,
}

API_HEADERS_2 = {
    'Host': LENTA_HOST,
    'X-Platform': 'omniapp',
    'X-Retail-Brand': 'lo',
}

EXPERIMENTS_HEADER = (
    'exp_a_a.default,exp_address_intercom.test,exp_advertising_carousel.default,'
    'exp_assembly_cost_location.cart,exp_badge_list_listing.default,'
    'exp_bottom_filters.default,exp_cardOne_available.test,exp_card_in_listing.old,'
    'exp_card_in_listing_v2.2_column,exp_cart_new_carousel.default,'
    'exp_catalog_tag_navigation.test,exp_cl_omni_action.test,'
    'exp_cl_omni_authorization.true,exp_cl_omni_main.test,'
    'exp_cl_omni_refusalprintreceipts.default,exp_cl_omni_support.true,'
    'exp_click_collect.test,exp_closable_banner.test,exp_deducting_points.test,'
    'exp_default_replacement_method.control,exp_description_payment_type.test,'
    'exp_edit_info.control,exp_editing_info.default,exp_editing_through_cancel.default,'
    'exp_email_edit_enabled.true,exp_email_pop_up_enabled.false,'
    'exp_feedback_chat_enabled.false,exp_feedback_pop_up_enabled.true,'
    'exp_feedback_pop_up_new.default,exp_fullscreen.test,exp_hide_address.default,'
    'exp_hide_promo_prompt.default,exp_hide_sorting_type_discount.false,'
    'exp_in_app_update.default,exp_interval_delivery.default,'
    'exp_is_new_filters_enabled.true,exp_is_new_permissions_flow_enabled.true,'
    'exp_is_reviews_enabled.true,exp_is_sdk_binding_card_enabled.test,'
    'exp_is_sdk_payment_enabled.test,exp_lentapay.test,exp_listing_swipe.default,'
    'exp_loader_cart.bottom,exp_local_sorting.true,'
    'exp_main_carousel_previous_orders.default,exp_main_carousel_previous_orders_short.default,'
    'exp_main_category_carousel.default,exp_main_label_new.default,'
    'exp_map_entry_new.default,exp_mission_mvp.test,exp_new_matrix.default,'
    'exp_new_notifications.default,exp_new_notifications_show_unauthorized.test,'
    'exp_new_nps_keyboard.default,exp_new_nps_slider.default,exp_new_promo.default,'
    'exp_new_status.default,exp_newui_authorization.test,exp_newui_cart.default,'
    'exp_newui_cart_button.default,exp_newui_cart_cancel_editing.default,'
    'exp_newui_cart_check_edit.default,exp_newui_cart_delivery.default,'
    'exp_newui_chips.default,exp_newui_cs.default,exp_newui_delivery_address.default,'
    'exp_newui_evaluate_order.default,exp_newui_history.default,exp_newui_pdp.test,'
    'exp_newui_profile.default,exp_no_free_delivery.default,'
    'exp_notification_on_main_page.test,exp_notification_on_main_page_close_button.true,'
    'exp_nps_default_rate.rate_5,exp_omni_cart.test,exp_omni_order_history.test,'
    'exp_omni_price.test,exp_onboarding_sbp.default,exp_pdp_ds_alsobuy.default,'
    'exp_personal_promotions_available.default,exp_profile_bell.test,'
    'exp_profile_chips_goods_carousel.default,exp_profile_login.false,'
    'exp_profile_settings_email.default,exp_profile_stories.test,'
    'exp_purchase_history.default,exp_reset_sorting_type.test,exp_sbp_enabled.test,'
    'exp_scroll_cancel_order.default,exp_sdk_binding_card_enabled.test,'
    'exp_sdk_payment_enabled.test,exp_search.new,exp_search_bottom.default,'
    'exp_search_category_by_query.test,exp_search_history.default,'
    'exp_search_local_popularity.test,exp_search_newuisuggestions.default,'
    'exp_search_related_categories.default,exp_search_short_listing.25,'
    'exp_search_sort_enabled.true,exp_search_suggestions_popular.default,'
    'exp_search_tags.default,exp_socium_videos.default,exp_success_page_banner.default,'
    'exp_time_to_add_items.test_1,exp_tips.test,exp_total_price.test_2_down,'
    'exp_total_price_in_bottom.default,exp_use_loyalty_points.test,exp_without_restriction.default'
)


def generate_device_id(base_device_id=BASE_DEVICE_ID):
    random_key = ''.join(
        random.choice(string.ascii_lowercase + string.digits)
        for _ in range(12)
    )
    return base_device_id.format(random_key=random_key)
