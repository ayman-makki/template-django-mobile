
# PushToken

Serializer for PushToken model.

## Properties

Name | Type
------------ | -------------
`id` | number
`token` | string
`deviceId` | string
`deviceName` | string
`isActive` | boolean
`createdAt` | Date
`modifiedAt` | Date

## Example

```typescript
import type { PushToken } from ''

// TODO: Update the object below with actual values
const example = {
  "id": null,
  "token": null,
  "deviceId": null,
  "deviceName": null,
  "isActive": null,
  "createdAt": null,
  "modifiedAt": null,
} satisfies PushToken

console.log(example)

// Convert the instance to a JSON string
const exampleJSON: string = JSON.stringify(example)
console.log(exampleJSON)

// Parse the JSON string back to an object
const exampleParsed = JSON.parse(exampleJSON) as PushToken
console.log(exampleParsed)
```

[[Back to top]](#) [[Back to API list]](../README.md#api-endpoints) [[Back to Model list]](../README.md#models) [[Back to README]](../README.md)


