# NotificationsApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**notificationsLogsList**](NotificationsApi.md#notificationslogslist) | **GET** /api/notifications/logs/ | List notification history |
| [**notificationsLogsRetrieve**](NotificationsApi.md#notificationslogsretrieve) | **GET** /api/notifications/logs/{id}/ |  |
| [**notificationsPushTokensList**](NotificationsApi.md#notificationspushtokenslist) | **GET** /api/notifications/push-tokens/ | List user\&#39;s push tokens |
| [**notificationsPushTokensRegisterCreate**](NotificationsApi.md#notificationspushtokensregistercreate) | **POST** /api/notifications/push-tokens/register/ | Register push token |
| [**notificationsPushTokensUnregisterCreate**](NotificationsApi.md#notificationspushtokensunregistercreate) | **POST** /api/notifications/push-tokens/unregister/ | Unregister push token |



## notificationsLogsList

> PaginatedNotificationLogList notificationsLogsList(page)

List notification history

Get the notification history for the current user.

### Example

```ts
import {
  Configuration,
  NotificationsApi,
} from '';
import type { NotificationsLogsListRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NotificationsApi(config);

  const body = {
    // number | A page number within the paginated result set. (optional)
    page: 56,
  } satisfies NotificationsLogsListRequest;

  try {
    const data = await api.notificationsLogsList(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **page** | `number` | A page number within the paginated result set. | [Optional] [Defaults to `undefined`] |

### Return type

[**PaginatedNotificationLogList**](PaginatedNotificationLogList.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## notificationsLogsRetrieve

> NotificationLog notificationsLogsRetrieve(id)



ViewSet for viewing notification history.  Provides read-only access to the user\&#39;s notification logs.

### Example

```ts
import {
  Configuration,
  NotificationsApi,
} from '';
import type { NotificationsLogsRetrieveRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NotificationsApi(config);

  const body = {
    // number | A unique integer value identifying this log de notification.
    id: 56,
  } satisfies NotificationsLogsRetrieveRequest;

  try {
    const data = await api.notificationsLogsRetrieve(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **id** | `number` | A unique integer value identifying this log de notification. | [Defaults to `undefined`] |

### Return type

[**NotificationLog**](NotificationLog.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## notificationsPushTokensList

> PaginatedPushTokenList notificationsPushTokensList(page)

List user\&#39;s push tokens

Get all push tokens registered for the current user.

### Example

```ts
import {
  Configuration,
  NotificationsApi,
} from '';
import type { NotificationsPushTokensListRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NotificationsApi(config);

  const body = {
    // number | A page number within the paginated result set. (optional)
    page: 56,
  } satisfies NotificationsPushTokensListRequest;

  try {
    const data = await api.notificationsPushTokensList(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **page** | `number` | A page number within the paginated result set. | [Optional] [Defaults to `undefined`] |

### Return type

[**PaginatedPushTokenList**](PaginatedPushTokenList.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## notificationsPushTokensRegisterCreate

> PushToken notificationsPushTokensRegisterCreate(pushTokenRegister)

Register push token

Register a new push token for the current user. If the token already exists for this user, it will be reactivated.

### Example

```ts
import {
  Configuration,
  NotificationsApi,
} from '';
import type { NotificationsPushTokensRegisterCreateRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NotificationsApi(config);

  const body = {
    // PushTokenRegister
    pushTokenRegister: ...,
  } satisfies NotificationsPushTokensRegisterCreateRequest;

  try {
    const data = await api.notificationsPushTokensRegisterCreate(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **pushTokenRegister** | [PushTokenRegister](PushTokenRegister.md) |  | |

### Return type

[**PushToken**](PushToken.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **201** |  |  -  |
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## notificationsPushTokensUnregisterCreate

> notificationsPushTokensUnregisterCreate(pushTokenUnregister)

Unregister push token

Unregister (deactivate) a push token for the current user.

### Example

```ts
import {
  Configuration,
  NotificationsApi,
} from '';
import type { NotificationsPushTokensUnregisterCreateRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new NotificationsApi(config);

  const body = {
    // PushTokenUnregister
    pushTokenUnregister: ...,
  } satisfies NotificationsPushTokensUnregisterCreateRequest;

  try {
    const data = await api.notificationsPushTokensUnregisterCreate(body);
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters


| Name | Type | Description  | Notes |
|------------- | ------------- | ------------- | -------------|
| **pushTokenUnregister** | [PushTokenUnregister](PushTokenUnregister.md) |  | |

### Return type

`void` (Empty response body)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **204** | No response body |  -  |
| **404** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

