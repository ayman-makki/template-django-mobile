# UsersApi

All URIs are relative to *http://localhost*

| Method | HTTP request | Description |
|------------- | ------------- | -------------|
| [**usersDeleteAccountDestroy**](UsersApi.md#usersdeleteaccountdestroy) | **DELETE** /api/users/delete-account/ |  |
| [**usersMePartialUpdate**](UsersApi.md#usersmepartialupdate) | **PATCH** /api/users/me/ |  |
| [**usersMeRetrieve**](UsersApi.md#usersmeretrieve) | **GET** /api/users/me/ |  |
| [**usersMeUpdate**](UsersApi.md#usersmeupdate) | **PUT** /api/users/me/ |  |
| [**usersSyncCreate**](UsersApi.md#userssynccreate) | **POST** /api/users/sync/ |  |



## usersDeleteAccountDestroy

> usersDeleteAccountDestroy()



Delete the current user\&#39;s account.  This will permanently delete the user from Django. Note: The Firebase account should be deleted separately from the mobile app.

### Example

```ts
import {
  Configuration,
  UsersApi,
} from '';
import type { UsersDeleteAccountDestroyRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new UsersApi(config);

  try {
    const data = await api.usersDeleteAccountDestroy();
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters

This endpoint does not need any parameter.

### Return type

`void` (Empty response body)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: Not defined


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **204** | No response body |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## usersMePartialUpdate

> UserCurrent usersMePartialUpdate(patchedUserCurrent)



Get or update the current user\&#39;s profile.  GET: Returns the current user\&#39;s profile data PUT: Full update of the user\&#39;s profile PATCH: Partial update of the user\&#39;s profile

### Example

```ts
import {
  Configuration,
  UsersApi,
} from '';
import type { UsersMePartialUpdateRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new UsersApi(config);

  const body = {
    // PatchedUserCurrent (optional)
    patchedUserCurrent: ...,
  } satisfies UsersMePartialUpdateRequest;

  try {
    const data = await api.usersMePartialUpdate(body);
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
| **patchedUserCurrent** | [PatchedUserCurrent](PatchedUserCurrent.md) |  | [Optional] |

### Return type

[**UserCurrent**](UserCurrent.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |
| **400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## usersMeRetrieve

> UserCurrent usersMeRetrieve()



Get or update the current user\&#39;s profile.  GET: Returns the current user\&#39;s profile data PUT: Full update of the user\&#39;s profile PATCH: Partial update of the user\&#39;s profile

### Example

```ts
import {
  Configuration,
  UsersApi,
} from '';
import type { UsersMeRetrieveRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new UsersApi(config);

  try {
    const data = await api.usersMeRetrieve();
    console.log(data);
  } catch (error) {
    console.error(error);
  }
}

// Run the test
example().catch(console.error);
```

### Parameters

This endpoint does not need any parameter.

### Return type

[**UserCurrent**](UserCurrent.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: Not defined
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |
| **400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## usersMeUpdate

> UserCurrent usersMeUpdate(userCurrent)



Get or update the current user\&#39;s profile.  GET: Returns the current user\&#39;s profile data PUT: Full update of the user\&#39;s profile PATCH: Partial update of the user\&#39;s profile

### Example

```ts
import {
  Configuration,
  UsersApi,
} from '';
import type { UsersMeUpdateRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new UsersApi(config);

  const body = {
    // UserCurrent (optional)
    userCurrent: ...,
  } satisfies UsersMeUpdateRequest;

  try {
    const data = await api.usersMeUpdate(body);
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
| **userCurrent** | [UserCurrent](UserCurrent.md) |  | [Optional] |

### Return type

[**UserCurrent**](UserCurrent.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |
| **400** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


## usersSyncCreate

> UserCurrent usersSyncCreate(userSync)



Sync user profile data from the mobile app.  This endpoint is called after Firebase authentication to sync additional user data (name, phone, etc.) with the Django backend. It can be used for initial profile setup or updates.

### Example

```ts
import {
  Configuration,
  UsersApi,
} from '';
import type { UsersSyncCreateRequest } from '';

async function example() {
  console.log("🚀 Testing  SDK...");
  const config = new Configuration({ 
    // To configure API key authorization: cookieAuth
    apiKey: "YOUR API KEY",
  });
  const api = new UsersApi(config);

  const body = {
    // UserSync (optional)
    userSync: ...,
  } satisfies UsersSyncCreateRequest;

  try {
    const data = await api.usersSyncCreate(body);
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
| **userSync** | [UserSync](UserSync.md) |  | [Optional] |

### Return type

[**UserCurrent**](UserCurrent.md)

### Authorization

[cookieAuth](../README.md#cookieAuth)

### HTTP request headers

- **Content-Type**: `application/json`, `application/x-www-form-urlencoded`, `multipart/form-data`
- **Accept**: `application/json`


### HTTP response details
| Status code | Description | Response headers |
|-------------|-------------|------------------|
| **200** |  |  -  |

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)

